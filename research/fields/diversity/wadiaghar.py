"""Read the printed chronology bars and bound shell deposition at Wadi Aghar."""

from pathlib import Path
import sys
import re
import numpy as np
import pymupdf
from scipy.special import ndtr
from torfawaz import read

# Top to bottom by visual inspection of Kadowaki et al. (2022), Fig. 15.
WADI = ["64", "65", "62", "C24", "27", "66", "63", "28"]
STRATA = np.array([0, 0, 1, 2, 2, 2, 2, 3])


def bars(a, cut):
    ticks = np.flatnonzero((a < 210).sum(0) > 990)
    runs = np.split(ticks, np.flatnonzero(np.diff(ticks) > 1) + 1)
    grid = np.array([g.mean() for g in runs[1:-1]])
    np.testing.assert_array_equal(grid, np.arange(369.5, 1320, 190))
    result = []
    for i in range(26):
        center = round(67.5 + i * 44.32)
        candidates = []
        for line in a[center - 3 : center + 4]:
            ink = np.flatnonzero(line[375:1317] < cut) + 375
            candidates.extend(np.split(ink, np.flatnonzero(np.diff(ink) > 1) + 1))
        v = max(candidates, key=len)
        assert len(v) > 5
        result.append([40 - (v.mean() - grid[2]) / 19, (v[-1] - v[0]) / 38])
    return np.array(result)


def extract(root):
    rows, _ = read(root)
    with pymupdf.open(root / "tor.pdf") as doc:
        (ref,) = doc[42].get_images()
        pix = pymupdf.Pixmap(doc, ref[0])
        raster = np.frombuffer(pix.samples, np.uint8).reshape(1281, 1382)
        table = re.sub(r"\s", "", doc[12].get_text())
    ranges = bars(raster, 90)
    print("max midpoint and half-width shifts (ka) relative to threshold 90")
    for threshold in [50, 70, 110, 130]:
        print(threshold, *np.abs(bars(raster, threshold) - ranges).max(0).round(4))
    shells = (
        np.array([[rows[k][7], rows[k][6]] for k in [7, 6, 2, 1, 5, 4, 0, 3]]) / 1000
    )
    check = ranges[:8, 0, None] + ranges[:8, 1, None] * np.array([-1, 1])
    print("max Tor shell endpoint discrepancy ka", round(abs(check - shells).max(), 4))
    assert abs(check - shells).max() < 0.2
    osl = np.array(
        [
            list(map(int, re.search(r"(\d{2})±(\d+)$", row).groups()))
            for row in table.split("OSL-")[1:]
        ]
    )
    assert osl.shape == (10, 2)
    print("max Tor sediment discrepancy ka, midpoint then half bar divided by two")
    diff = np.abs(osl - ranges[8:18] / [1, 2]).max(0)
    print(*diff.round(4))
    assert max(diff) < 0.55
    return ranges[18:]


def feasible(data, layers, scale, common):
    lo, hi = (data[:, 0, None] + scale * data[:, 1, None] * np.array([-1, 1])).T
    # Earliest lower bound forced by all overlying deposits, in BP coordinates.
    for i in np.unique(layers):
        m = layers == i
        before = layers < i
        if before.any():
            lo[m] = np.maximum(lo[m], lo[before].max())
        if common:
            lo[m] = lo[m].max()
    return np.all(lo <= hi + 1e-10), lo


def required(data, layers, common):
    vals = [(0.0, -1, -1)]
    for i, (a, u) in enumerate(data):
        for j, (b, v) in enumerate(data):
            if i != j and (
                layers[i] < layers[j] or (common and layers[i] == layers[j])
            ):
                vals.append(((a - b) / (u + v), i, j))
    score, i, j = max(vals)
    assert feasible(data, layers, score, common)[0]
    return score, i, j


def report(root):
    w = extract(root)
    print("sample midpoint, half-width, younger and older endpoints in ka")
    for name, (a, b) in zip(WADI, w):
        print(name, *np.round([a, b, a - b, a + b], 4))
    for common in [False, True]:
        print("one age per layer", common, "omit, minimum scale, binding samples")
        for omit in [-1, 3, 2]:
            ok = np.arange(len(w)) != omit
            score, i, j = required(w[ok], STRATA[ok], common)
            ids = np.array(WADI)[ok]
            print(
                "none" if omit == -1 else WADI[omit],
                round(score, 4),
                ids[i] if score else "-",
                ids[j] if score else "-",
            )
    print(
        "shell shift, scale, upper bound on delay (ka), negative means incompatible, normal order probability"
    )
    gap = w[3, 0] - w[2, 0]
    widths = w[3, 1] + w[2, 1]
    sigma = np.linalg.norm(w[2:4, 1]) / 2
    for shift in [-1, -0.5, 0, 0.5, 1]:
        for scale in [0.5, 1]:
            print(
                shift,
                scale,
                round(gap + shift + scale * widths, 4),
                round(ndtr((gap + shift) / sigma), 5),
            )
    rows, _ = read(root)
    print(
        "C24 calendar shift ka, minimum oldest shell age at joint collection (ka) for first and repeat C20"
    )
    for shift in [-1, -0.5, 0, 0.5, 1]:
        lags = []
        for j in [4, 5]:
            oldest = max(rows[k][7] for k in [0, 3, j]) / 1000
            lags.append(max(0, oldest - w[3].sum() - shift))
        print(shift, *np.round(lags, 4))
    return w


def plot(w, path):
    import matplotlib.pyplot as plt

    fig, (a, b) = plt.subplots(1, 2, figsize=(10, 4.4), layout="constrained")
    for i, (m, h) in enumerate(w):
        color = "#ad4421" if i == 3 else "#086369" if i == 2 else "#526982"
        a.plot([m - h, m + h], [i, i], color=color, lw=1.5)
        a.plot([m - h / 2, m + h / 2], [i, i], color=color, lw=5)
        a.scatter(m, i, facecolor="white", edgecolor=color, zorder=3)
    a.axvspan(w[2, 0] - w[2, 1], w[3].sum(), color="#e0eddf", zorder=-1)
    a.set_yticks(
        range(8),
        [
            layer + "   " + ("Shell C24" if n == "C24" else "OSL " + n)
            for n, layer in zip(WADI, ["B", "B", "C", "D1", "D1", "D1", "D1", "D2"])
        ],
    )
    a.set(
        title="Dates by layer at Wadi Aghar",
        xlabel="Thousands of years before present",
        xlim=(58, 29),
        ylim=(7.6, -0.6),
    )
    for k in [1.5, 2.5, 6.5]:
        a.axhline(k, color="#d1d6d8", lw=0.8)
    x = np.linspace(0, 1, 101)
    b.axhline(0, color="#374254", lw=1)
    for shift, col in [(1, "#086369"), (0, "#2e405b"), (-1, "#ad4421")]:
        b.plot(
            x,
            w[3, 0] - w[2, 0] + shift + x * (w[2, 1] + w[3, 1]),
            color=col,
            lw=2,
            label={
                0: "As plotted",
                1: "Shell 1,000 years older",
                -1: "Shell 1,000 years younger",
            }[shift],
        )
    b.set(
        title="How much delay could fit?",
        xlabel="Fraction of each half-width used",
        ylabel="Upper bound on delay (thousands of years)",
        xlim=(0, 1),
    )
    b.legend(loc="lower right", fontsize=8, frameon=False)
    for ax in (a, b):
        ax.spines[["right", "top"]].set_visible(False)
    fig.savefig(path, dpi=160)


if __name__ == "__main__":
    plot(report(Path(sys.argv[1])), sys.argv[2])

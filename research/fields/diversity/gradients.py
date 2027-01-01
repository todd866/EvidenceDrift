"""Recheck reported regression summaries and the visible support in Figure 6."""

import hashlib
import re
import sys
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pymupdf
from PIL import Image

RGB = [(255, 0, 0), (51, 77, 128), (179, 77, 0), (0, 205, 0)]
LABELS = [
    "Same cluster",
    "Eurasia / East Asia",
    "Africa / Eurasia",
    "East Asia / Oceania or Americas",
]
COLS = ["#18635a", "#415597", "#ad521e", "#8e4580"]


def load(root):
    for name, h in [
        (
            "rose87.pdf",
            "da844844866a85bcd9420259df14642c039ade96f0d271e2631b8454d94b0dd1",
        ),
        ("g87.tif", "da67c03a49019c387ac06acbb271f2b8a4c4918619747e81daaf6ee97b1f56df"),
    ]:
        assert hashlib.sha256((root / name).read_bytes()).hexdigest() == h
    with pymupdf.open(root / "rose87.pdf") as doc:
        t = " ".join(doc[8].get_text().split())
        part = t.split("Excluding points that involve Hazara")[1].split("By dividing")[
            0
        ]
        vals = list(map(float, re.findall(r"0\.\d+", part)))
        assert len(vals) == 5
    with Image.open(root / "g87.tif") as im:
        a = np.asarray(im).astype(np.int16)
    assert a.shape == (1169, 2790, 3)
    xt = [313, 907, 1502, 2097, 2692]
    yt = [912, 774, 635, 496, 358, 219, 82]
    assert np.all(a[948:960, xt].max(2) < 100) and np.all(a[yt, 191:205].max(2) < 100)
    return (
        vals,
        a,
        np.polyfit(xt, np.arange(5) * 5, 1),
        np.polyfit(yt, np.arange(7) * 0.02, 1),
    )


def ink(a, xfit, yfit, tol):
    # All four classes use non-grey saturated colours.
    y, x = np.where(np.ptp(a, axis=2) > 45)
    pixels = a[y, x]
    for code in RGB:
        ok = np.max(abs(pixels - code), axis=1) <= tol
        dx = np.polyval(xfit, x[ok])
        yield dx[dx >= 0], np.polyval(yfit, y[ok])[dx >= 0]


def summary(v):
    small, large, _, d, b = v
    return (large - small) / (1 - small), 1000 * b / d


def bins(points, width, offset):
    x, y = points
    idx = np.floor((x - offset) / width)
    return {
        i: np.quantile(y[idx == i], [0.25, 0.5, 0.75])
        for i in np.unique(idx)
        if sum(idx == i) >= 100
    }


def main(root, out):
    v, a, xf, yf = load(root)
    print("R2 distance, full, intercept, D, B", v)
    print("partial R2, equivalent km", *np.round(summary(v), 6))
    print("rounding extrema")
    for sign in (-1, 1):
        print(
            *np.round(
                summary(
                    np.array(v)
                    + sign * np.array([-0.0005, 0.0005, 0, -0.00005, 0.00005])
                ),
                6,
            )
        )
    for tol in (0, 15, 35):
        points = list(ink(a, xf, yf, tol))
        print("RGB tolerance", tol, "pixel counts", *[len(x) for x, _ in points])
        for width in (0.5, 1, 2):
            for offset in (0, width / 2):
                q = [bins(p, width, offset) for p in points]
                for label, b in zip(LABELS[1:], q[1:]):
                    same = sorted(q[0].keys() & b.keys())
                    gaps = np.array([b[i][1] - q[0][i][1] for i in same])
                    overlap = sum(
                        max(b[i][0], q[0][i][0]) <= min(b[i][2], q[0][i][2])
                        for i in same
                    )
                    print(
                        width,
                        offset,
                        label,
                        len(same),
                        sum(gaps > 0),
                        overlap,
                        round(float(np.median(gaps)), 5) if same else "NA",
                    )
        if tol == 15:
            ref = [bins(p, 1, 0) for p in points]
            for label, p in zip(LABELS, ref):
                print(label, "bin left edge, visible quartiles")
                for i, z in p.items():
                    print(int(i), *np.round(z, 5))
    fig, ax = plt.subplots(figsize=(9, 5.2))
    for j, (label, table, col) in enumerate(zip(LABELS, ref, COLS)):
        xs = np.array(list(table)) + 0.5 + (j - 1.5) * 0.16
        lo, m, hi = np.stack(list(table.values())).T
        ax.vlines(xs, lo, hi, lw=2, color=col)
        ax.scatter(xs, m, s=26, label=label, color=col)
    ax.set(
        xlabel="Route distance (thousands of km, 1,000 km bins)",
        ylabel="Genetic distance",
        xticks=np.arange(0, 21, 2),
        xlim=(0, 20),
    )
    ax.set_title(
        "Gradual change and regional differences coexist",
        loc="left",
        weight="bold",
        pad=12,
    )
    ax.legend(frameon=False, loc="upper left")
    ax.spines[["right", "top"]].set_visible(False)
    fig.text(
        0.12,
        0.015,
        "Dots and bars summarise the visible ink in Figure 6. Overlapping markers hide observations.",
        size=9,
    )
    fig.tight_layout(rect=(0, 0.05, 1, 1))
    fig.savefig(out, dpi=130)


if __name__ == "__main__":
    main(Path(sys.argv[1]), sys.argv[2])

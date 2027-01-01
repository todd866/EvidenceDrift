"""Re-read Qafzeh dating series by layer and compare coastal geometry."""

import hashlib
import sys
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import rasterio
from PIL import Image
from scipy import ndimage
from scipy.optimize import isotonic_regression

TILE = "ETOPO_2022_v1_15s_N45E030_surface.tif"
HASH = {
    TILE: "f4d1005d3c43defc9e33260e119e4d36ad5fc18f7d452febf13f3d6223fb4c73",
    "qfig78.jpg": "2d1fb8f8497393526ef2185c8bc89c183c0c4d1c509bd3b867e11ccd709d5877",
    "spratt2016.txt": "4e0cdedb99a80ba57cf7df0c2f76c1b6700725e278a2deee952cbec7b87c9a0c",
}
# Table 1, Schwarcz et al. 1988, EU/LU in kyr, top to bottom.
OLD = np.array(
    [
        (92.1, 112),
        (94.2, 114),
        (94.7, 116),
        (95.2, 103),
        (87.7, 106),
        (99.7, 112),
        (102, 117),
        (111, 124),
        (107, 128),
        (119, 145),
        (82, 101),
        (95.9, 118),
        (118, 143),
        (73.7, 94),
        (74.2, 89.1),
        (95.3, 116),
    ]
)
LAYERS = {370: 15, 373: 15, 372: 17, 368: 19, 371: 19, 369: 21, 374: 0}
TL = np.repeat([17, 18, 19, 21, 22, 23], [6, 3, 4, 3, 3, 1])
GROUP = np.repeat([370, 373, 372, 374, 368, 371, 369], [2, 1, 1, 3, 4, 3, 5])
CS = np.repeat([370, 373, 372, 371, 369, 374], [2, 1, 1, 3, 5, 3])


def extract(path, threshold=13):
    x = np.asarray(Image.open(path).convert("RGB")).astype(np.int16)
    assert x.shape == (4233, 3059, 3)
    borders = np.flatnonzero((x[:3000].max(axis=2) < 100).sum(0) > 2250)
    left, right = [a.mean() for a in (borders[borders < 2000], borders[borders > 2000])]
    assert abs(left - 1477) < 1 and abs(right - 3017) < 1
    result = {}
    for name, lo, hi in [
        ("TL", 12, 666),
        ("EU", 755, 1360),
        ("LU", 1389, 2008),
        ("CS", 2475, 2958),
    ]:
        r, g, b = x[lo:hi, 1600:3000].transpose(2, 0, 1)
        mask = {
            "TL": r + g + b < 300,
            "EU": (b - r > 120) & (g < 110),
            "LU": (b - r > 120) & (g > 110),
            "CS": (r - g > 70) & (g < 110),
        }[name]
        pts = []
        for i, j in ndimage.find_objects(ndimage.label(mask, np.ones((3, 3)))[0]):
            if i.stop - i.start > 12 and j.stop - j.start > 80:
                core = np.flatnonzero(mask[i, j].sum(axis=0) > threshold)
                assert len(core) > 0
                pts.append(
                    (core.mean() + j.start + 1600 - left) * 140 / (right - left) + 40
                )
        result[name] = np.array(pts)
        assert len(pts) == {"TL": 20, "CS": 15}.get(name, 19)
    return result


def grouped(x, group):
    return {int(i): x[group == i].mean() for i in dict.fromkeys(group)}


def radius(a):
    # At radius r, a running maximum of lower endpoints is a feasible
    # nondecreasing fit iff it never exceeds the current upper endpoint.
    r = max(np.maximum.accumulate(a) - a) / 2
    assert np.all(np.maximum.accumulate(a - r) <= a + r + 1e-8)
    return r


def audit(d):
    for n, x in d.items():
        g = {"TL": TL, "CS": CS}.get(n, GROUP)
        m = grouped(x, g)
        print(
            n,
            f"mean of plotted points {x.mean():.2f}",
            "by layer" if n == "TL" else "by sample prefix",
        )
        print(" ".join(f"{k}={v:.2f}" for k, v in m.items()))
        if n == "TL":
            layers = m
        else:
            v = np.array(list(m.values()))
            print(
                f"equal prefixes {v.mean():.2f}; delete one {(v.sum() - v.max()) / (len(v) - 1):.2f} to {(v.sum() - v.min()) / (len(v) - 1):.2f}"
            )
            layers = grouped(v, np.array([LAYERS[i] for i in m]))
            layers.pop(0)
        a = np.array(list(layers.values()))
        fit = isotonic_regression(a).x
        print(
            "layer, equal mean, monotone fit",
            " ".join(f"{k}:{v:.1f}/{z:.1f}" for (k, v), z in zip(layers.items(), fit)),
        )
        print(
            f"minimum uniform adjustment {radius(a):.2f}, without shallowest {radius(a[1:]):.2f}"
        )
        if n == "CS":
            for k in m:
                vals = {i: v for i, v in m.items() if i != k and LAYERS[i]}
                ordered = grouped(
                    np.array(list(vals.values())), np.array([LAYERS[i] for i in vals])
                )
                print(f"omit {k}: {radius(np.array(list(ordered.values()))):.2f}")
    print("1988 means", OLD.mean(0), "sample SD", OLD.std(0, ddof=1))
    new = np.column_stack([d["EU"], d["LU"]])[GROUP != 374]
    print(
        "paired rows",
        len(new),
        "difference >2 kyr",
        np.sum(np.abs(new - OLD) > 2, axis=0),
        "max absolute",
        np.abs(new - OLD).max(0),
    )
    print("369 A-E early and linear values, original then plotted")
    for old, x in zip(OLD[-5:], new[-5:]):
        print(*old, *np.round(x, 1))
    print("369 mean by sequence")
    for x in [*OLD[-5:].T, *new[-5:].T, d["CS"][CS == 369]]:
        print(
            f"mean {x.mean():.2f}, omit one {(x.sum() - x.max()) / 4:.2f} to {(x.sum() - x.min()) / 4:.2f}"
        )


def coast(z, h):
    labs, _ = ndimage.label(z <= h, np.ones((3, 3)))
    assert labs[240, 0]
    wet = labs == labs[240, 0]
    i, j = np.where(wet & ~ndimage.binary_erosion(wet, border_value=1))
    lat, lon = 34 - (i + 0.5) / 240, 34 + (j + 0.5) / 240
    ds = []
    for y, x in [(32.68, 35.30), (32.69, 35.32)]:
        a = (
            np.sin(np.radians(lat - y) / 2) ** 2
            + np.cos(np.radians(lat))
            * np.cos(np.radians(y))
            * np.sin(np.radians(lon - x) / 2) ** 2
        )
        ds.append(12742 * np.arcsin(np.sqrt(a.min())))
    return ds


def routes(z, h):
    """Shortest land paths, and slope penalties in flat-equivalent km."""
    from scipy.sparse import csr_matrix
    from scipy.sparse.csgraph import dijkstra

    water, _ = ndimage.label(z <= h, np.ones((3, 3)))
    sea = water == water[240, 0]
    dry = z > h
    edge = dry & ndimage.binary_dilation(sea)
    idx = np.arange(z.size).reshape(z.shape)
    source = idx[int((34 - 32.68) * 240), int((35.30 - 34) * 240)]
    assert dry.flat[source] and water[240, 0]
    links = []
    dy = 6371 * np.pi / 180 / 240
    for i, j in [(0, 1), (1, 0), (1, 1), (1, -1)]:
        a, b = np.where(dry)
        ok = (a + i < z.shape[0]) & (b + j >= 0) & (b + j < z.shape[1])
        a, b = a[ok], b[ok]
        ok = dry[a + i, b + j]
        if j and i:
            ok &= dry[a, b + j] & dry[a + i, b]
        a, b = a[ok], b[ok]
        length = dy * np.hypot(i, j * np.cos(np.radians(34 - (a + 0.5 + i / 2) / 240)))
        slope = abs(z[a + i, b + j] - z[a, b]) / (length * 1000)
        links.append(np.stack([idx[a, b], idx[a + i, b + j], length, slope]))
    f, t, length, slope = np.hstack(links)
    result = []
    for penalty in [0, 5, 10]:
        w = length * (1 + penalty * slope)
        mat = csr_matrix((w, (f.astype(int), t.astype(int))), shape=(z.size, z.size))
        cost = dijkstra(mat, indices=source, directed=False)
        result.append(float(cost[edge.ravel()].min()))
    return result


def geometry(root, d):
    with rasterio.open(root / TILE) as ds:
        assert ds.bounds == (30, 30, 45, 45) and ds.shape == (3600, 3600)
        z = ds.read(1)[2640:3120, 960:1440]
    assert z.min() > -4000
    curve = np.array(
        [
            list(map(float, r.split()[:5]))
            for r in (root / "spratt2016.txt").read_text().splitlines()
            if r.split() and r.split()[0].isdigit()
        ]
    )
    grid = {h: coast(z, h) for h in range(-130, 26)}
    print(
        "scenario kyr | central, lower, upper metres | distances km | central second location km"
    )
    for age in (92, 94, 95, 98, 100, 109, 115, 120, 121):
        levels = [round(np.interp(age, curve[:, 0], curve[:, i])) for i in [1, 3, 4]]
        print(
            age,
            *levels,
            *[round(float(grid[h][0]), 1) for h in levels],
            round(float(grid[levels[0]][1]), 1),
        )
    print(
        "sea metres | nearest water km | minimum land km | penalty 5 and 10 equivalent km"
    )
    for h in (-80, -46, -42, -40, 0, 3, 15):
        print(h, *[round(float(u), 1) for u in [grid[h][0], *routes(z, h)]])
    x = np.arange(80, 131)
    a = np.array(
        [
            [grid[round(np.interp(t, curve[:, 0], curve[:, i]))][0] for t in x]
            for i in [1, 3, 4]
        ]
    )
    print(
        "80-130 kyr across three curves km",
        round(float(a.min()), 1),
        round(float(a.max()), 1),
    )
    fig, (ax, bx) = plt.subplots(
        1, 2, figsize=(10, 4.7), gridspec_kw={"width_ratios": [1.08, 1]}
    )
    for ix, (name, values) in enumerate(d.items()):
        group = {"TL": TL, "CS": CS}.get(name, GROUP)
        layers = group if name == "TL" else np.array([LAYERS[k] for k in group])
        shown = layers > 0
        ax.scatter(
            values[shown],
            layers[shown] + (ix - 1.5) * 0.17,
            s=25,
            color=["#134057", "#158377", "#c69019", "#9d364a"][ix],
            marker=["o", "s", "^", "D"][ix],
            label=["Flint", "Early", "Linear", "Combined"][ix],
        )
    ax.set(
        yticks=[15, 17, 18, 19, 21, 22, 23, 24],
        ylim=(24.6, 14),
        xlabel="Age estimate (thousand years ago)",
        ylabel="Layer",
    )
    ax.set_yticklabels(["XV", "XVII", "XVIII", "XIX", "XXI", "XXII", "XXIII", "XXIV"])
    for v, n in [(21, 2), (22, 1), (24, 2)]:
        ax.axhspan(v - 0.35, v + 0.35, color="#f2ebdf", zorder=-1)
        ax.text(143, v, f"{n} shell" + ("s" if n > 1 else ""), va="center", size=9)
    ax.legend(loc="upper right", ncol=2, fontsize=8, bbox_to_anchor=(1, 0.78))
    ax.set_title("Dating samples and worn shells", weight="bold", loc="left", size=12)
    bx.fill_between(x, a[1], a[2], color="#c4e0df")
    bx.plot(x, a[0], color="#165962", lw=2)
    for age in [92, 109, 121]:
        v = a[0, age - 80]
        bx.scatter(age, v, color="#9d364a", zorder=4)
        bx.annotate(
            f"{v:.0f} km",
            (age, v),
            xytext=(0, -18 if age == 121 else 10),
            textcoords="offset points",
            ha="center",
            size=9,
        )
    bx.set(
        xlabel="Thousands of years ago",
        ylabel="Nearest connected water (km)",
        ylim=(0, 52),
    )
    bx.set_title("Model shore distance from Qafzeh", weight="bold", loc="left", size=12)
    for axis in (ax, bx):
        axis.spines[["right", "top"]].set_visible(False)
        axis.grid(axis="x", alpha=0.15)
    fig.tight_layout()
    fig.savefig(sys.argv[2], dpi=150)


def main(root):
    for n, h in HASH.items():
        if hashlib.sha256((root / n).read_bytes()).hexdigest() != h:
            raise ValueError(n)
    d = extract(root / "qfig78.jpg")
    print(
        "maximum digitisation change, kyr",
        round(
            float(
                max(
                    abs(x - d[k]).max()
                    for t in (10, 16)
                    for k, x in extract(root / "qfig78.jpg", t).items()
                )
            ),
            3,
        ),
    )
    audit(d)
    geometry(root, d)


if __name__ == "__main__":
    main(Path(sys.argv[1]))

"""Which observations can distinguish access to Hormuz in a nearest-gateway model?"""

from pathlib import Path
import sys
import numpy as np
import openpyxl
from oahub import read, travel, arc
from hubpower import SITES


def points(root):
    d, _, grid = read(root)
    book = openpyxl.load_workbook(root / "hub.xlsx", read_only=True, data_only=True)
    names = np.array([r[0] for r in list(book["Supplementary Data 11"].values)[3:]])
    book.close()
    return names[d[:, 0] > 0], d[d[:, 0] > 0], grid


def path(a, b):
    # Normalise the chord to sample the shorter spherical arc.
    def vector(pt):
        y, x = np.radians(pt)
        return np.array([np.cos(y) * np.cos(x), np.cos(y) * np.sin(x), np.sin(y)])

    p = np.linspace(
        vector(a),
        vector(b),
        int(np.ceil(arc(np.array([a]), np.array([b]))[0, 0] * 2)) + 1,
    )
    x, y, z = p.T
    return np.degrees(
        np.column_stack([np.arctan2(z, np.hypot(x, y)), np.arctan2(y, x)])
    )


def low(grid, a, b):
    p = path(a, b)
    i, j = np.floor((p - [90, -180]) * [-6, 6]).astype(int).T
    return grid[i, j].min()


def distances(geo, grid):
    c, x, d = travel(geo, grid, -80, 5)
    ix = arc(SITES[:2], c).argmin(1)
    assert np.allclose(c[ix], SITES[:2])
    cf, flat, _ = travel(geo, np.zeros_like(grid), -80, 5)
    neighbourhoods = [
        np.flatnonzero((abs(c - site) <= 0.500001).all(1)) for site in SITES[:2]
    ]
    return (
        x[ix],
        d[ix],
        flat[arc(SITES[:2], cf).argmin(1)],
        [
            (v[a, None, :] - v[b, :][None, :, :]).reshape(-1, len(geo))
            for v in (x, d)
            for a, b in [neighbourhoods]
        ],
    )


def report(root):
    names, d, grid = points(root)
    age, y, x, k, w = d.T
    geo = d[:, 1:3]
    graph, direct, flat, nearby = distances(geo, grid)
    strict = w > 0.75
    for label, gaps in zip(("grid", "direct"), nearby):
        counts = (gaps[:, strict] > 0).sum(1)
        old = (gaps[:, strict & (age > 5000)] > 0).sum(1)
        print(
            label,
            "anchor pairs, no change, changed min/median/max, pairs affecting older",
            len(gaps),
            int(sum(counts == 0)),
            counts.min(),
            np.median(counts),
            counts.max(),
            int(sum(old > 0)),
        )
        print(
            "groups affected, counts",
            [
                (str(names[i]), int(sum(gaps[:, i] > 0)))
                for i in np.flatnonzero(strict & (gaps > 0).any(0))
            ],
        )
    cells = np.indices((150, 360)).reshape(2, -1).T * [-0.5, 0.5] + [79.75, -29.75]
    snap = arc(SITES[:2], cells[arc(geo, cells).argmin(1)])
    for key, cost in zip(
        ["grid", "direct", "flat", "snapped"], (graph, direct, flat, snap)
    ):
        print(key, "All dated groups nearer Hormuz", names[cost[0] > cost[1]].tolist())
    eligible = strict & (graph[0] > graph[1])
    print("group BP W grid direct flat snapped minimum elevations upland Hormuz")
    for i in np.flatnonzero(eligible):
        print(
            names[i],
            int(age[i]),
            round(w[i], 5),
            *[f"{(v[0, i] - v[1, i]):.2f}" for v in (graph, direct, flat, snap)],
            *[low(grid, a, geo[i]) for a in SITES[:2]],
        )
    for i in np.flatnonzero((age > 5000) & (graph[0] > graph[1])):
        print(
            "older excluded",
            names[i],
            age[i],
            round(w[i], 5),
            *[round(v[0, i] - v[1, i], 2) for v in (graph, direct)],
        )
    for threshold in [0, 0.7, 0.75, 0.775, 0.8, 0.825, 0.85]:
        j = w > threshold
        print(
            "W >",
            threshold,
            "n, changed grid/direct, changed BP>5000 grid/direct",
            j.sum(),
            *[
                np.sum(j & (c[0] > c[1]) & (age > t))
                for t in (0, 5000)
                for c in (graph, direct)
            ],
        )
    for c in (graph, direct):
        print("grid" if c is graph else "direct")
        delta = c[0] - c[1]
        print(
            "max saving and squared distance change",
            round(delta[strict].max(), 2),
            round((np.maximum(delta[strict], 0) ** 2).sum(), 2),
        )
        for fee in (0, 10, 25, 40, 100, 140):
            print("access cost", fee, "changed", np.sum(strict & (delta > fee)))
        tr = strict & ~eligible
        design = np.column_stack([np.ones(len(age)), np.log1p(age / 1000), c[0]])
        coef = np.linalg.lstsq(design[tr], k[tr], rcond=None)[0]
        pred = design @ coef
        alt = pred - coef[-1] * np.maximum(delta, 0)
        print(
            "fit on unchanged groups",
            tr.sum(),
            "slope per 1000 km",
            round(coef[-1] * 1000, 7),
        )
        for i in np.flatnonzero(eligible):
            print(names[i], *[f"{v[i]:.7f}" for v in (k, pred, alt)])
        print(
            "held-out RMSE",
            *[
                f"{np.mean((v[eligible] - k[eligible]) ** 2) ** 0.5:.7f}"
                for v in (pred, alt)
            ],
        )


if __name__ == "__main__":
    report(Path(sys.argv[1]))

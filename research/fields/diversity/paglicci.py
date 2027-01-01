"""Reanalyse Paglicci Table 2 with teeth and layers as the units."""

from itertools import combinations
from math import comb
from pathlib import Path
import sys
import numpy as np
from scipy.stats import f_oneway
import rasterio
from ostunishore import TILE, distance, marine

# Lugli et al. Table 2. Old to young, period 0..3, layer, PA number,
# (mean - .708)*1e5, reported 2 sigma *1e5, spot count.
data = [
    (0, "23a", 130, 13, 77, 7),
    (0, "22e", 129, 0, 89, 4),
    (1, "21d", 40, 35, 36, 4),
    (1, "21c", 111, 45, 27, 5),
    (1, "21c", 112, 12, 53, 4),
    (1, "20e", 95, 45, 100, 4),
    (1, "20d", 92, 52, 106, 2),
    (1, "20d", 93, 39, 88, 6),
    (1, "20d", 94, 80, 111, 7),
    (2, "19a", 91, 100, 56, 6),
    (2, "18b", 90, 59, 70, 2),
    (3, "16a", 87, 121, 41, 3),
    (3, "14", 83, 128, 32, 4),
    (3, "12f", 82, 130, 28, 3),
]


def units(grouped):
    rows = {}
    for p, l, i, x, s, n in data:
        rows.setdefault((p, l if grouped else i), []).append(x)
    return np.array([(p, np.mean(v)) for (p, _), v in rows.items()]).T


def exact(x, k):
    target = sum(x[-k:])
    return int(sum(sum(c) >= target for c in combinations(x, k))), comb(len(x), k)


def contrasts(x):
    # Compare all cuts allowing at least two layers on each side.
    return [
        (
            i,
            np.mean(x[i:]) - np.mean(x[:i]),
            np.sum((x[:i] - x[:i].mean()) ** 2) + np.sum((x[i:] - x[i:].mean()) ** 2),
        )
        for i in range(2, len(x) - 1)
    ]


def predict(y):
    # Fixed break between layers 18b and 16a. Ranks carry no year scale.
    t = np.arange(len(y))
    models = [
        np.ones((len(y), 1)),
        np.column_stack([np.ones(len(y)), t >= 8]),
        np.column_stack([np.ones(len(y)), t]),
        np.column_stack([np.ones(len(y)), t, t >= 8]),
    ]
    for m in models:
        residual = []
        for j in t:
            keep = t != j
            residual.append(
                y[j] - m[j] @ np.linalg.lstsq(m[keep], y[keep], rcond=None)[0]
            )
        print(
            "layer LOO RMSE, MAE, full coefficients",
            round(float(np.mean(np.square(residual)) ** 0.5), 2),
            round(float(np.mean(np.abs(residual))), 2),
            np.linalg.lstsq(m, y, rcond=None)[0].round(2).tolist(),
        )


def analyse():
    rows = np.array([[p, x, s, n] for p, _, _, x, s, n in data])
    p, x, s, n = rows.T
    means = np.array([np.average(x[p == j], weights=n[p == j]) for j in range(4)])
    between = np.sum(n * (means[p.astype(int)] - np.average(x, weights=n)) ** 2)
    within = np.sum((n - 1) * (s / 2) ** 2 + n * (x - means[p.astype(int)]) ** 2)
    print(
        "spots, means, approximate ANOVA F from rounded summaries (sample SD)",
        int(n.sum()),
        means.round(3).tolist(),
        round(float((between / 3) / (within / (n.sum() - 4))), 3),
    )
    for grouped in [False, True]:
        p, x = units(grouped)
        groups = [x[p == j] for j in range(4)]
        stat, prob = f_oneway(*groups)
        print(
            "units, means, F, p",
            len(x),
            [round(float(a.mean()), 2) for a in groups],
            round(float(stat), 3),
            round(float(prob), 7),
        )
        for j in [0, 1, 2]:
            print("from period", j, "exact upper count, total", exact(x[p >= j], 3))
    print("cut after n layers, difference, residual SS")
    for i, d, r in contrasts(x):
        print(i, round(float(d), 2), round(float(r), 2))
    predict(x)
    for lo, hi in [(0, 80), (26, 57), (13, 98), (13, 81)]:
        print(
            "baseline",
            lo,
            hi,
            "inside by period",
            [
                [i for p, l, i, v, s, n in data if p == j and lo <= v <= hi]
                for j in range(4)
            ],
        )
    print("above .70920", [i for _, _, i, v, _, _ in data if v > 120])


def route(z, lat, lon, level, sea, start, grade):
    # One-way surface path to any dry cell sharing an edge with marine water.
    from scipy.sparse import coo_matrix
    from scipy.sparse.csgraph import dijkstra
    from scipy.ndimage import binary_dilation

    land = z > level
    assert land[start]
    coast = land & binary_dilation(sea)
    i, j = np.where(land)
    u = []
    v = []
    w = []
    for di, dj in [(0, 1), (1, 0), (1, 1), (1, -1)]:
        valid = (i + di < z.shape[0]) & (j + dj >= 0) & (j + dj < z.shape[1])
        a, b = i[valid], j[valid]
        c, d = a + di, b + dj
        good = land[c, d] & land[a, d] & land[c, b]
        a, b, c, d = [x[good] for x in (a, b, c, d)]
        flat = distance(lat[a, 0], lon[0, b], lat[c, 0], lon[0, d])
        dz = (z[c, d] - z[a, b]) / 1000
        ok = np.abs(dz) <= grade * flat
        u.append((a * z.shape[1] + b)[ok])
        v.append((c * z.shape[1] + d)[ok])
        w.append(np.hypot(flat, dz)[ok])
    G = coo_matrix(
        (np.concatenate(w), (np.concatenate(u), np.concatenate(v))),
        shape=(z.size, z.size),
    ).tocsr()
    length = dijkstra(
        G, directed=False, indices=np.ravel_multi_index(start, z.shape)
    ).reshape(z.shape)
    return float(length[coast].min())


def coast(root):
    with rasterio.open(root / TILE) as ds:
        assert ds.bounds == (15, 30, 30, 45)
        z = ds.read(1, window=((240, 1200), (0, 960)))
        row, col = ds.index(15.61, 41.65)
        seeds = [(i - 240, j) for i, j in [ds.index(18.5, 41.5)]]
    assert z.min() > -10000
    lat = 44 - (np.arange(960)[:, None] + 0.5) / 240
    lon = 15 + (np.arange(960)[None, :] + 0.5) / 240
    km = distance(41.65, 15.61, lat, lon)
    for level in [0, -80, -100, -110, -120, -130, -140]:
        mask = marine(z, level, seeds)
        sub = np.s_[280:840, :480]
        routes = [
            round(
                route(
                    z[sub],
                    lat[280:840],
                    lon[:, :480],
                    level,
                    mask[sub],
                    (row - 520, col),
                    g,
                ),
                2,
            )
            for g in [0.2, 0.1]
        ]
        i, j = np.unravel_index(np.argmin(np.where(mask, km, np.inf)), km.shape)
        print(
            "level, tile km, lat lon, routes 20% 10%",
            level,
            *(round(float(v), 3) for v in (km[i, j], lat[i, 0], lon[0, j])),
            *routes,
        )


if __name__ == "__main__":
    analyse()
    coast(Path(sys.argv[1]))

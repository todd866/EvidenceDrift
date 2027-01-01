"""When does the contact location cease to affect the minimum rate?"""

import hashlib
import sys
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import rasterio
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import dijkstra

from contactmap import read

POINTS = {
    "Chag": (51.44, 83.15),
    "Vindija": (46.30, 16.08),
    "Carmel": (32.67, 34.97),
    "Zagros": (33, 48),
    "Gulf": (27, 51),
    "Caucasus": (43, 43),
    "Central Asia": (40, 68),
    "Arabian side": (27, 49.5),
    "Iranian side": (28.8, 51.3),
}


def terrain(root):
    path = root / "earth68.grd"
    assert (
        hashlib.sha256(path.read_bytes()).hexdigest()
        == "b881500f34739b844658ecb00ce86d9352f9a2a45a1e88f26b914d496ea1b38e"
    )
    with rasterio.open(path) as ds:
        z = ds.read(1)[270:680, 1920:2680] * ds.scales[0] + ds.offsets[0]
    i, j = np.indices(z.shape)
    return 62.95 - i * 0.1, 12.05 + j * 0.1, z


def km(y, x, a, b):
    h = (
        np.sin(np.radians(y - a) / 2) ** 2
        + np.cos(np.radians(y))
        * np.cos(np.radians(a))
        * np.sin(np.radians(x - b) / 2) ** 2
    )
    return 12742 * np.arcsin(np.sqrt(h))


def graph(y, x, ok, long=True, cost=None):
    # Edges require the full rectangle of touched cells to be open.
    ids = np.arange(ok.size).reshape(ok.shape)
    edges = []
    for di, dj in [(0, 1), (1, 0), (1, 1), (1, -1)] + (
        [(1, 2), (1, -2), (2, 1), (2, -1)] if long else []
    ):
        h, w = ok.shape[0] - di, ok.shape[1] - abs(dj)
        start = max(0, -dj)
        mask = np.logical_and.reduce(
            [
                ok[i : i + h, j : j + w]
                for i in range(di + 1)
                for j in range(abs(dj) + 1)
            ]
        )
        a = ids[:h, start : start + w][mask]
        b = a + di * ok.shape[1] + dj
        edges.append((a, b, km(y.flat[a], x.flat[a], y.flat[b], x.flat[b])))
    a, b, d = map(np.concatenate, zip(*edges))
    if cost is not None:
        d *= (cost.flat[a] + cost.flat[b]) / 2
    g = csr_matrix((d, (a, b)), shape=(ok.size, ok.size))
    return g + g.T


def rates(d, s, c, v):
    base = np.maximum(d[0] / (s - c), d[1] / (s - v)) * 0.025
    floor = base.min()
    assert np.isfinite(floor)
    rows = []
    for r in d[2:]:
        threshold = s + 0.025 * r[base == floor].min() / floor
        rr = [np.maximum(base, r * 0.025 / (t - s)).min() for t in (100, 110, 117)]
        rows.append([threshold, *rr])
    return floor, np.array(rows)


def run(y, x, z, sea=-20, black=-20, casp=-30, cap=1e5, long=True, penalty=0):
    level = np.where(
        (x >= 45) & (x < 56) & (y >= 35) & (y < 51),
        casp,
        np.where((x >= 27) & (x < 43) & (y >= 40.7) & (y < 48), black, sea),
    )
    ok = (z > level) & (z <= cap)
    graph1 = graph(y, x, ok, long, 1 + penalty * np.maximum(0, (z - 1000) / 1000))
    # Restrict snapping to component containing Chag.
    nodes = []
    moves = []
    for a, b in POINTS.values():
        delta = np.where(ok, km(y, x, a, b), np.inf)
        k = delta.argmin()
        if not nodes:
            ok = ok & np.isfinite(dijkstra(graph1, indices=k)).reshape(ok.shape)
        nodes.append(k)
        moves.append(delta.flat[k])
    return dijkstra(graph1, indices=nodes), moves, (y.flat[nodes[4]], x.flat[nodes[4]])


SETTINGS = {
    "Open grid": {"sea": -1e5, "black": -1e5, "casp": -1e5},
    "Reference": {},
    "Low Caspian": {"casp": -60},
    "High Caspian": {"casp": 0},
    "Low Black": {"black": -80},
    "High Black": {"black": 0},
    "Low sea": {"sea": -40},
    "High sea": {"sea": 0},
    "Altitude cost": {"penalty": 1},
    "Below 2000 m": {"cap": 2000},
    "Below 1500 m": {"cap": 1500},
    "Eight directions": {"long": False},
}


def main(root, out):
    y, x, z = terrain(root)
    models = read(root)[1]
    result = []
    print("Snapping km in order", *POINTS)
    print("fit | cave floor | origin | threshold ka | 100 110 117 ka rates")
    for label, kw in SETTINGS.items():
        d, moves, gulf = run(y, x, z, **kw)
        print(label, *np.round(moves, 2), "Gulf cell", *np.round(gulf, 2))
        rows = []
        for i, (l, r, (c, _, v)) in models.items():
            assert l[0] < 100 and 117 < r[0]
            base, arr = rates(d, l[0], c, v)
            for name, row in zip(list(POINTS)[2:], arr):
                print(i - 38, round(base, 5), name, *np.round(row, 5))
            rows.append(arr)
        result.append(rows)
    plot(np.array(result), out)


def plot(data, out):
    f, axes = plt.subplots(1, 2, figsize=(12, 7), sharey=True)
    for i, ax in enumerate(axes):
        for j, (name, col) in enumerate(
            zip(
                list(POINTS)[2:],
                [
                    "#ac4328",
                    "#24725b",
                    "#cf8c00",
                    "#3b649a",
                    "#783f8c",
                    "#007788",
                    "#ad578e",
                ],
            )
        ):
            ax.scatter(
                data[:, i, j, 0],
                np.arange(len(data)) + (j - 3) * 0.12,
                label=name,
                c=col,
                s=24,
            )
        ax.axvspan([121.066, 119.504][i], 160, color="#eeeeee", zorder=-1)
        ax.axvline(117, ls="--", color="0.45", lw=1)
        ax.set(
            yticks=np.arange(len(data)),
            yticklabels=SETTINGS.keys(),
            xlim=(92, max(132, np.max(data[:, :, :, 0]) + 2)),
            xlabel="Thousands of years before present",
            title=f"Joint fit S{24 + i}",
        )
        ax.grid(axis="y", alpha=0.2)
        ax.spines[["left", "right", "top"]].set_visible(False)
    axes[0].invert_yaxis()
    f.suptitle(
        "How early must contact occur for only the two caves to set the rate?",
        weight="bold",
    )
    f.legend(
        *axes[0].get_legend_handles_labels(), loc="lower center", ncol=7, frameon=False
    )
    f.tight_layout(rect=(0, 0.06, 1, 1))
    f.savefig(out, dpi=150)


if __name__ == "__main__":
    main(Path(sys.argv[1]), sys.argv[2])

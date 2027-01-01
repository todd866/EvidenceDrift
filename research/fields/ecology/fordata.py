"""Optimistic distances between land components. Unsuitable for navigation."""

from hashlib import sha256
from pathlib import Path
import sys
import numpy as np
import rasterio
from scipy import ndimage
from scipy.spatial import cKDTree

PINS = {
    120: "e3a867f603e09fc491b90e9172b79d58393bf6f6a0fe9c30bf2cda7266b8f2fd",
    135: "7af01101d440685200d3f348e4e525769d05d0655232d4b00831104f769956d9",
}


def grid(folder):
    parts = []
    for west, pin in PINS.items():
        path = folder / f"n{west}"
        assert sha256(path.read_bytes()).hexdigest() == pin
        with rasterio.open(path) as src:
            assert tuple(src.bounds) == (west, -15, west + 15, 0)
            assert src.shape == (3600, 3600)
            parts.append(src.read(1))
    z = np.hstack(parts)[960:2400, 2160:4320]
    assert np.isfinite(z).all() and z.min() > -11000
    return z


def sphere(row, col):
    lat = np.radians(-4 - (row + 0.5) / 240)
    lon = np.radians(129 + (col + 0.5) / 240)
    return np.column_stack(
        (np.cos(lat) * np.cos(lon), np.cos(lat) * np.sin(lon), np.sin(lat))
    )


def graph(z, h, conn):
    land = z > h
    labels, n = ndimage.label(land, ndimage.generate_binary_structure(2, conn))
    aru, ford, yam = [
        labels[int((y - 4) * 240), int((x - 129) * 240)]
        for x, y in [(134.5, 6.2), (131.957, 7.036), (131.4, 7.5)]
    ]
    assert min(aru, ford, yam) and aru != ford
    sizes = np.bincount(labels.ravel())
    ids = [aru, ford] + [i for i in range(1, n + 1) if i not in (aru, ford)]
    row, col = np.where(land & ~ndimage.binary_erosion(land))
    group = labels[row, col]
    xyz = sphere(row, col)
    trees = [cKDTree(xyz[group == i]) for i in ids]
    distances = np.zeros((n, n))
    for i, a in enumerate(trees):
        for j, b in enumerate(trees[:i]):
            big, small = sorted((a, b), key=lambda t: -t.n)
            chord = big.query(small.data)[0].min()
            distances[i, j] = distances[j, i] = 12742 * np.arcsin(chord / 2)
    return distances, sizes[ids], ford == yam, ndimage.maximum(z, labels, ids) - h


def shortest(d, allowed, cap=np.inf):
    """Minimum total under a leg cap. Source 0, target 1."""
    cost = np.full(len(d), np.inf)
    cost[0] = 0
    prev = {}
    todo = allowed.copy()
    while True:
        i = np.argmin(np.where(todo, cost, np.inf))
        if not todo[i] or not np.isfinite(cost[i]):
            return np.inf, []
        if i == 1:
            path = [1]
            while path[-1]:
                path.append(prev[path[-1]])
            return cost[1], path[::-1]
        todo[i] = False
        for j in np.flatnonzero(todo & (d[i] <= cap) & (cost[i] + d[i] < cost)):
            cost[j], prev[j] = cost[i] + d[i, j], i


def limit(d, values):
    """Largest uniform stop threshold still permitting legs <=100 km."""
    feasible = 0
    for v in np.unique(values[2:]):
        allowed = values >= v
        allowed[:2] = True
        if not shortest(d, allowed, 100)[1]:
            break
        feasible = v
    return feasible


def best(d, sizes, minimum):
    allowed = sizes >= minimum
    allowed[:2] = True
    choices = np.unique(d)
    lo, hi = -1, len(choices) - 1
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if shortest(d, allowed, choices[mid])[1]:
            hi = mid
        else:
            lo = mid
    cap = choices[hi]
    total, path = shortest(d, allowed, cap)
    return shortest(d, allowed)[0], cap, total, path


if __name__ == "__main__":
    z = grid(Path(sys.argv[1]))
    print(
        "level conn minCells FordYam direct shortest minMax totalAtMinMax legs(km) stopCells maxCellsAt100 maxReliefAt100(m)"
    )
    for h in (0, -50, -70, -90, -120):
        for conn in (1, 2):
            d, sizes, joined, relief = graph(z, h, conn)
            area, peak = (limit(d, v) for v in (sizes, relief))
            for minimum in (1, 500, 5000):
                short, cap, total, path = best(d, sizes, minimum)
                legs = "/".join(f"{d[i, j]:.1f}" for i, j in zip(path, path[1:]))
                stops = "/".join(str(sizes[i]) for i in path[1:-1])
                print(
                    h,
                    conn * 4,
                    minimum,
                    int(joined),
                    f"{d[0, 1]:.1f} {short:.1f} {cap:.1f} {total:.1f}",
                    legs,
                    stops or "-",
                    int(area),
                    f"{peak:.2f}",
                )
                if h == -70 and minimum == 1:
                    omit = path[-2]
                    assert sizes[omit] == 3 and relief[omit] == 17
                    reduced = sizes.copy()
                    reduced[omit] = 0
                    print(
                        "# exclude only final stop, minimum longest leg km",
                        round(float(best(d, reduced, 1)[1]), 1),
                    )

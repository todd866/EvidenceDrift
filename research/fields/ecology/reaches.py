"""Possible river access on the moving Cape coast, not a runoff model."""

import struct
import subprocess
import sys
from pathlib import Path

import numpy as np
from scipy import ndimage as ndi

from shelfarea import R, grid, levels, ocean


def route(binary, z, areas):
    data = (
        struct.pack("=ii", *z.shape)
        + z.astype("=f8").tobytes()
        + areas.astype("=f8").tobytes()
    )
    raw = subprocess.check_output([binary], input=data)
    return np.frombuffer(raw, dtype="=f8").reshape(z.shape)


def distance(mask, step):
    if not mask.any():
        return np.full(mask.shape, np.inf)
    return ndi.distance_transform_edt(
        ~mask, sampling=(step, step * np.cos(np.deg2rad(35)))
    )


def catchment(binary, z, step):
    lat = np.deg2rad(32.5) + (np.arange(len(z)) + 0.5) * step / R
    area = np.broadcast_to((step**2 * np.cos(lat))[:, None], z.shape)
    return route(binary, z, area)


# GeoNames ZA, CC BY 4.0, selected stream features, rounded to .001 degrees.
# Feature ID, latitude south, longitude east. See REACHES.md.
CHECKS = [
    (951909, 34.020, 23.904),
    (986937, 34.143, 24.842),
    (988694, 34.016, 23.002),
    (990594, 34.092, 22.148),
    (991282, 34.042, 23.382),
    (993324, 33.996, 24.931),
    (997428, 34.117, 22.099),
    (999599, 34.056, 22.240),
    (1000652, 34.343, 21.886),
    (1000665, 34.070, 22.948),
    (1003110, 33.963, 25.022),
    (1007502, 34.365, 21.000),
    (1015748, 34.404, 20.847),
    (1018402, 33.979, 23.647),
]


def check_modern(z, w, ca, step, factor):
    d = distance(ocean(z, 0), step)
    band = (z > 0) & (d <= 5)
    print(
        "modern area cutoff, checks within 2km, median km, % modern 5km band within 2km"
    )
    for size in (25, 100, 500):
        dc = distance((ca >= size) & (z > 0), step)
        obs = [
            dc[int((lat - 32.5) * 240 / factor), int((lon - 19.5) * 240 / factor)]
            for _, lat, lon in CHECKS
        ]
        print(
            size,
            sum(int(v <= 2) for v in obs),
            f"{np.median(obs):.2f} {100 * w[band & (dc <= 2)].sum() / w[band].sum():.2f}",
        )


def walk(land, targets, step, limit):
    # Four directions. Only the last step can leave dry land.
    from scipy.sparse import csr_matrix
    from scipy.sparse.csgraph import dijkstra

    ix = np.arange(land.size).reshape(land.shape)
    edges = []
    for axis, weight in [(0, step), (1, step * np.cos(np.deg2rad(35)))]:
        u, v = np.moveaxis(ix, axis, 0)[:-1], np.moveaxis(ix, axis, 0)[1:]
        for a, b in [(u, v), (v, u)]:
            valid = land.ravel()[b] & (land | targets).ravel()[a]
            edges.append((a[valid], b[valid], np.full(valid.sum(), weight)))
    i, j, c = map(np.concatenate, zip(*edges, strict=True))
    graph = csr_matrix((c, (i, j)), shape=(land.size, land.size))
    return dijkstra(
        graph, indices=np.flatnonzero(targets), min_only=True, limit=limit
    ).reshape(land.shape)


def paths(z, w, step, ca, seq):
    # Limit search to a strip that contains all within-budget paths.
    near = np.ones_like(z, dtype=bool)
    minimum = np.full(z.shape, np.inf)
    for h in sorted(set(seq)):
        wet = ocean(z, h)
        ds = distance(wet, step)
        minimum = np.minimum(minimum, ds)
        strip = (z > h) & (ds <= 5.001)
        shore = wet & ndi.binary_dilation(strip)
        wd = walk(strip, shore, step, 5)
        near &= (z > h) & (wd <= 5)
    land = z > max(seq)
    for size, back in [(100, 1), (25, 1), (500, 1), (100, 3)]:
        source = (ca >= size) & land & (minimum >= back)
        print("route area cutoff and marine setback", size, back)
        yield route_case(z, w, step, land, source, near)


def route_case(z, w, step, land, source, near):
    river = walk(land & (distance(source, step) <= 1.001), source, step, 1)
    both = near & (river <= 1)
    print(
        "four-way persistent sea area, joint area, drowned area",
        *(f"{w[k].sum():.2f}" for k in (near, both, both & ocean(z, 0))),
    )
    return both


def linked(z, w, step, now, h, bases, output=None):
    wet = ocean(z, h)
    shore = (z > h) & (distance(wet, step) <= 1)
    land = (z > h) & (distance(bases, step) <= 10.001)
    reach = walk(land, bases, step, 10)
    dryreach = walk(land, bases & ~now, step, 10)
    print(
        "100ka work band km2, % drowned",
        f"{w[shore].sum():.2f} {100 * w[shore & now].sum() / w[shore].sum():.2f}",
    )
    print(
        "km, reached km2, % work band reached, % reached work drowned, % reached linked to surviving base, % reached drowned linked to surviving base"
    )
    for km in (5, 10):
        hit = shore & (reach <= km)
        dry = hit & (dryreach <= km)
        if output and km == 5:
            from reach_map import render

            render(output, step, wet, now, bases & ~now, dry & now)
        print(
            km,
            *(
                f"{v:.2f}"
                for v in (
                    w[hit].sum(),
                    100 * w[hit].sum() / w[shore].sum(),
                    100 * w[hit & now].sum() / w[hit].sum(),
                    100 * w[dry].sum() / w[hit].sum(),
                    100 * w[dry & now].sum() / w[hit & now].sum(),
                )
            ),
        )


def report(root, binary, factor):
    z, w, step = grid(root, factor)
    ca = catchment(binary, z, step)
    now = ocean(z, 0)
    series = [levels(root)[a] for a in range(95, 106)]
    print("arcsec", 15 * factor)
    check_modern(z, w, ca, step, factor)
    for i, base in enumerate(paths(z, w, step, ca, [v[0] for v in series])):
        if i == 0:
            walked = base
        linked(
            z,
            w,
            step,
            now,
            series[5][0],
            base,
            sys.argv[3] if len(sys.argv) > 3 and i == 0 and factor == 1 else None,
        )
    print(
        "low high river-min setback sea-radius river-radius | sea-area joint-area joint-drowned% joint-share% dry-joint-share% onshore-source-area"
    )
    for j, seq in enumerate(zip(*series)):
        lo, hi = min(seq), max(seq)
        ds = distance(ocean(z, lo), step)
        dh = distance(ocean(z, hi), step)
        for size, back in (
            [(100, 1), (25, 1), (500, 1), (100, 0), (100, 3), (100, 5)]
            if not j
            else [(100, 1)]
        ):
            src = (ca >= size) & (z > hi) & (dh >= back)
            dr = distance(src, step)
            don = distance(src & (z > 0), step)
            for sea, river in (
                [(2, 1), (5, 1), (5, 2), (10, 1)]
                if size == 100 and back == 1 and not j
                else [(5, 1)]
            ):
                band = (z > hi) & (ds <= sea)
                both = band & (dr <= river)
                s = w[band].sum()
                b = w[both].sum()
                print(
                    lo,
                    hi,
                    size,
                    back,
                    sea,
                    river,
                    *(
                        ("NA" if x == "NA" else f"{x:.2f}")
                        for x in [
                            s,
                            b,
                            (100 * w[both & now].sum() / b if b else "NA"),
                            100 * b / s,
                            100 * w[both & ~now].sum() / w[band & ~now].sum(),
                            w[band & (don <= river)].sum(),
                        ]
                    ),
                )
                if (j, size, back, sea, river) == (0, 100, 1, 5, 1):
                    assert not (walked & ~both).any()
                    print("west, sea area, joint area, surviving joint area")
                    for k in range(6):
                        m = (
                            (np.arange(z.shape[1]) - 120 // factor) // (240 // factor)
                        ) == k
                        print(
                            20 + k,
                            *(
                                f"{w[v & m].sum():.2f}"
                                for v in (band, both, both & ~now)
                            ),
                        )


if __name__ == "__main__":
    for f in [1, 2]:
        report(Path(sys.argv[1]), sys.argv[2], f)

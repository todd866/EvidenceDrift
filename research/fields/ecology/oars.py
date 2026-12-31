"""One opportunity for water travel on each outward and return journey."""

import sys
from collections import defaultdict
from pathlib import Path

import numpy as np
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import dijkstra

from bypass import forest, outlet, steps
from reaches import distance, paths
from shelfarea import grid, levels, ocean


def homes(bases, z, step, ca, parent, size, back, high, h):
    sources = (
        (ca >= size) & (z > high) & (distance(ocean(z, high), step) >= back)
    ).ravel()
    dry = (z > high).ravel()
    wet = ocean(z, h).ravel()
    groups = defaultdict(set)
    for i in np.flatnonzero(bases).tolist():
        for j, _ in steps(i, dry, z.shape[1], step, 1):
            if sources[j]:
                s = outlet(j, parent, wet)
                assert s is not None
                groups[s].add(i)
    return groups


def graph_parts(land, water, step, diagonal=False):
    # Two identical land layers, joined only in order through connected sea.
    assert not (land & water).any()
    ids = np.full(land.shape, -1, int)
    ids[land] = np.arange(land.sum())
    ids[water] = np.arange(water.sum()) + land.sum()
    n = int(land.sum())
    offset = n + int(water.sum())
    x = step * np.cos(np.deg2rad(35))
    edges = [[], [], []]

    def add(k, u, v, c):
        edges[k].append((u, v, np.full(u.size, c)))

    for r, c, cost in [(0, 1, x), (1, 0, step)] + (
        [(1, 1, np.hypot(step, x)), (1, -1, np.hypot(step, x))] if diagonal else []
    ):
        a = (slice(None, -r or None), slice(max(-c, 0), -c if c > 0 else None))
        b = (slice(r, None), slice(max(c, 0), c if c < 0 else None))
        for k, mask in enumerate([land, water]):
            ok = mask[a] & mask[b]
            if r and c:
                ok &= mask[a[0], b[1]] & mask[b[0], a[1]]
            add(k, ids[a][ok], ids[b][ok], cost)
        if not (r and c):
            for j, l in [(a, b), (b, a)]:
                ok = land[j] & water[l]
                add(2, ids[j][ok], ids[l][ok], cost)
    return (
        ids,
        n,
        offset,
        [tuple(map(np.concatenate, zip(*items, strict=True))) for items in edges],
    )


def network(parts, speed, delay, keep=None):
    _, n, offset, edges = parts
    u, v, d = edges[0]
    p, q, s = edges[1]
    a, b, c = edges[2]
    if keep is not None:
        a, b, c = a[keep], b[keep], c[keep]
    # Transition from centre to boundary on land, boundary to centre in water.
    fee = (c * (1 + 1 / speed) + delay) / 2
    rows = np.r_[u, v, u + offset, v + offset, p, q, a, b]
    cols = np.r_[v, u, v + offset, u + offset, q, p, b, a + offset]
    return csr_matrix(
        (np.r_[d, d, d, d, s / speed, s / speed, fee, fee], (rows, cols)),
        shape=(offset + n, offset + n),
    )


def journeys(parts, groups, targets, speed, delay, keep=None):
    g = network(parts, speed, delay, keep)
    ids, _, offset, _ = parts
    starts = [ids.ravel()[sorted(k)] for k in groups.values()]
    end = ids.ravel()[targets]
    assert min(i.min() for i in starts) >= 0 and min(end) >= 0

    def costs(src):
        d = dijkstra(g, indices=src, min_only=True, limit=10.00001)
        return d[end], d[end + offset]

    return np.array([costs(k) for k in starts]).transpose(1, 0, 2)


def statistics(routes, w, budget):
    foot, boat = routes <= budget + 1e-8
    a, b = foot.sum(0), (foot | boat).sum(0)
    # If one permission controls all craft, losing it removes exactly b>0,a=0.
    reached = w[b > 0].sum()
    solo = w[a == 1].sum()
    largest = max(w[o & (b == 1)].sum() for o in foot | boat)
    gain = w[(a == 1) & (b >= 2)].sum()
    assert np.all(a <= b)
    return [
        w[a > 0].sum(),
        reached,
        w[(a == 0) & (b == 1)].sum(),
        w[(a == 0) & (b >= 2)].sum(),
        100 * w[b >= 2].sum() / reached,
        100 * w[(a == 1) & (b >= 2)].sum() / solo,
        100 * w[(a == 0) & (b > 0)].sum() / reached,
        100 * largest / reached,
        gain,
    ]


def stress(parts, groups, work, step, w, factor):
    # Split the coast into approximately 1 km squares and vary which
    # quarter allow transfer. The phase shifts cycle through every square.
    ids, n, _, edges = parts
    yy, xx = np.unravel_index(np.flatnonzero((ids >= 0) & (ids < n)), ids.shape)
    x = xx[edges[2][0]]
    y = yy[edges[2][0]]
    print("limited shores: factor seed phase accepted% budget then standard columns")
    results = defaultdict(list)
    for seed in range(3):
        rng = np.random.default_rng(998 + seed)
        codes = rng.integers(0, 4, (600, 650))
        a = codes[
            ((y + 0.5) * step).astype(int),
            ((x + 0.5) * step * np.cos(np.deg2rad(35))).astype(int),
        ]
        for phase in range(4):
            keep = a == phase
            d = journeys(parts, groups, work, 2, 1, keep)
            for km in (5, 10):
                out = statistics(d, w, km)
                results[km].append(out)
                print(
                    "ports",
                    factor,
                    seed,
                    phase,
                    f"{100 * keep.mean():.2f}",
                    km,
                    *(f"{v:.2f}" for v in out),
                )
    for km, rows in results.items():
        for label, op in [("min", np.min), ("median", np.median), ("max", np.max)]:
            print("ports", factor, label, km, *(f"{v:.2f}" for v in op(rows, axis=0)))


def effective(outward, inward):
    return 2 / (1 / outward + 1 / inward)


def clock(parts, groups, work, w, factor):
    print(
        "clock: grid, walk out/back km/h, paddle out/back km/h, round-trip hours, standard columns"
    )
    for wo, wi, po, pi in [
        (4, 4, 3.9, 3.9),
        (4, 2, 3.9, 3.9),
        (4, 2, 3.9, 2.6),
        (2, 2, 3.9, 3.9),
    ]:
        land = effective(wo, wi)
        water = effective(po, pi)
        d = journeys(parts, groups, work, water / land, 0.25 * land)
        for hours in (2.5, 5):
            out = statistics(d, w, hours * land / 2)
            print("clock", factor, wo, wi, po, pi, hours, *(f"{v:.2f}" for v in out))


def report(root, binary, factor):
    z, w, step = grid(root, factor)
    ca, parent = forest(binary, z, step)
    seq = [levels(root)[a][0] for a in range(95, 106)]
    h = seq[5]
    wet = ocean(z, h)
    work = ((z > h) & (distance(wet, step) <= 1) & (w > 0)).ravel()
    base = next(paths(z, w, step, ca, seq))
    groups = homes(base, z, step, ca, parent, 100, 1, max(seq), h)
    for diagonal in [False, True]:
        parts = graph_parts(
            (z > h) & (distance(wet, step) <= 10.01),
            wet & (distance(z > h, step) <= 16),
            step,
            diagonal,
        )
        for speed, delay in (
            [(1, 0), (1, 1), (1.5, 1), (2, 1), (2, 2), (3, 1)]
            if not diagonal
            else [(1, 1), (2, 1)]
        ):
            d = journeys(parts, groups, work, speed, delay)
            for km in (5, 10):
                print(
                    factor,
                    diagonal,
                    speed,
                    delay,
                    km,
                    *(f"{v:.2f}" for v in statistics(d, w.ravel()[work], km)),
                    flush=True,
                )

        if not diagonal:
            clock(parts, groups, work, w.ravel()[work], factor)
            stress(parts, groups, work, step, w.ravel()[work], factor)


if __name__ == "__main__":
    print(
        "grid factor, diagonals, speed, overhead, budget, foot km2, combined km2, new with 1 or 2+ outlets km2, % 2+, % walking singles gaining backup, % fleet dependent, % largest outlet loss, backup gain km2"
    )
    for factor in (1, 2):
        report(Path(sys.argv[1]), sys.argv[2], factor)

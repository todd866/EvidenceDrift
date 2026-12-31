"""Can one fixed inland location keep reaching different work sites?"""

import sys
from pathlib import Path

import numpy as np

from reaches import catchment, distance, walk
from shelfarea import grid, levels, ocean

MAX = 20


def to_site(land, targets, step, limit=MAX):
    assert not (targets & ~land).any()
    if not targets.any():
        return np.full(land.shape, np.inf)
    strip = land & (distance(targets, step) <= limit + 0.001)
    return walk(strip, targets, step, limit)


def scenarios(z, step, seq, band, today):
    # Connected water sets are nested. At the high stand the dry
    # network is smallest and the inland setback is shortest.
    dry = z > max(seq)
    setback = distance(ocean(z, max(seq)), step)
    same = dry.copy()
    best = np.full(z.shape, np.inf)
    worst = np.zeros(z.shape)
    visible = np.zeros(z.shape)
    for h in seq:
        land = z > h
        work = land & (distance(ocean(z, h), step) <= band)
        same &= work
        d = to_site(land, work, step)
        best = np.minimum(d, best)
        worst = np.maximum(d, worst)
        visible = np.maximum(visible, to_site(land, work & ~today, step))
    fixed = to_site(dry, same, step)
    assert (worst <= fixed + 1e-8).all() and (worst <= visible + 1e-8).all()
    return dry, setback, best, worst, fixed, visible


def areas(w, base, fields, r):
    best, worst, fixed, visible = fields
    return np.array([w[base & (d <= r)].sum() for d in (best, worst, fixed, visible)])


def emit(label, a):
    anydate, all_dates, fixed, visible = a
    values = [
        *a,
        100 * all_dates / anydate,
        100 * (1 - fixed / all_dates),
        100 * (1 - visible / all_dates),
    ]
    print(label, *(f"{v:.2f}" for v in values))


def local(dry, high, straight, worst, step, radius, budget):
    # A necessary condition: reach a high-water target which is within
    # radius of some target at every date. Ignore access to the latter.
    possible = to_site(dry, high & (straight <= radius), step, budget) <= budget
    # A sufficient route goes via a fixed high-water point each time.
    # Split the path budget at several different detour lengths.
    sure = np.zeros_like(dry)
    for d in [0, 0.5, 1, 2, 3, 5]:
        if d <= radius:
            sure |= to_site(dry, high & (worst <= d), step, budget - d) <= budget - d
    assert not (sure & ~possible).any()
    return sure, possible


def neighbourhood(z, w, step, seq, dry, dist, base, fields, r):
    high = dry & (dist <= 1)
    straight = np.zeros_like(z)
    for h in seq:
        work = (z > h) & (distance(ocean(z, h), step) <= 1)
        straight = np.maximum(straight, distance(work, step))
    _, worst, fixed, visible = fields
    always = base & (worst <= r)
    total = w[always].sum()
    print(
        "all dates switch and need drowned",
        f"{w[always & (fixed > r) & (visible > r)].sum():.2f}",
    )
    print("radius km, % all needing a larger displacement lower upper")
    for d in [0, 0.5, 1, 2, 3, 5]:
        sure, possible = local(dry, high, straight, worst, step, d, r)
        if d == 0:
            assert np.array_equal(sure, fixed <= r) and np.array_equal(possible, sure)
        assert not (sure & (worst > r)).any()
        print(
            d, *(f"{100 * w[always & ~m].sum() / total:.2f}" for m in [possible, sure])
        )


def report(root, binary, factor):
    z, w, step = grid(root, factor)
    ca = catchment(binary, z, step)
    today = ocean(z, 0)
    lev = levels(root)
    print("grid", factor * 15, "arcsec")
    print(
        "column band setback catchment walk | ever all fixed surviving | % all/ever, % all needing switch, % all needing now drowned"
    )
    for col, band in [(0, 1), (0, 2), (1, 1), (2, 1)] if factor == 1 else [(0, 1)]:
        seq = [lev[i][col] for i in range(105, 94, -1)]
        dry, dist, *fields = scenarios(z, step, seq, band, today)
        for size in [100, 25, 500] if (col, band, factor) == (0, 1, 1) else [100]:
            near = to_site(dry, dry & (ca >= size) & (dist >= 1), step, 1) <= 1
            for setback in (
                [5, 3, 8] if (col, band, size, factor) == (0, 1, 100, 1) else [5]
            ):
                base = near & dry & (dist >= setback)
                for r in (10, 15, 20):
                    a = areas(w, base, fields, r)
                    emit(f"{col} {band} {setback} {size} {r}", a)
                    if (col, band, size, setback, factor, r) == (0, 1, 100, 5, 1, 15):
                        neighbourhood(z, w, step, seq, dry, dist, base, fields, r)
                        print("west edge, same columns")
                        bins = np.array(
                            [
                                areas(
                                    w,
                                    base & ((np.arange(w.shape[1]) - 120) // 240 == k),
                                    fields,
                                    r,
                                )
                                for k in range(6)
                            ]
                        )
                        np.testing.assert_allclose(bins.sum(0), a)
                        for k, b in enumerate(bins):
                            emit(str(k + 20), b)
                        print("omit one strip")
                        for k, b in enumerate(bins):
                            emit(str(k + 20), a - b)
                        print(
                            "all dates inland area now underwater",
                            f"{w[base & today & (fields[1] <= r)].sum():.2f}",
                        )


if __name__ == "__main__":
    for f in (1, 2):
        report(Path(sys.argv[1]), sys.argv[2], f)

"""Sensitivity of frontal contact to loss of support. See BACKING.md."""
from itertools import product

import numpy as np
from scipy.ndimage import label

from compliant import arrest
from lobes import LAYOUT
from rim import front, scan
from transfer import edits, onset

ENERGY = np.array([1600.])
EPS = 1e-7


def first_run(lines):
    # Number of contiguous occupied cells from the first occupied cell.
    assert len(lines) and lines.any(axis=1).all()
    after = np.arange(lines.shape[1]) >= lines.argmax(axis=1)[:, None]
    return np.logical_and.accumulate(lines | ~after, axis=1).sum(axis=1) - (~after).sum(axis=1)


def solve(gap, weights):
    c, f, t = arrest(gap, weights, 100, ENERGY)
    w = np.maximum(0, t[0] - gap)
    np.testing.assert_allclose(weights @ (w*w) + 100*c*c, ENERGY)
    np.testing.assert_allclose(weights @ w + 100*c, f)
    return c[0], t[0]


def threshold(g, move, mask, t):
    # Compare work on the original and modified patch at the old stop.
    old = np.maximum(0, t-g)**2
    new = np.maximum(0, t-g+move)**2
    if not new[mask].sum():
        return 0.
    return (old.sum()-new[~mask].sum()) / new[mask].sum()


def trials(v, cut, height):
    groups, _ = label(v > cut)
    bone = groups == 1 + np.bincount(groups.ravel())[1:].argmax()
    x, y, z = front(v, cut).T
    lines = bone[(x-28).astype(int), :, (z/2-20).astype(int)]
    np.testing.assert_array_equal(lines.argmax(axis=1)+15, y)
    run = first_run(lines)
    for xc in (79, 135):
        ray = (x-xc, y-50, 92-z)
        shift = edits(ray, height)[0]
        for u, h, r in product((-8, 0, 8), range(-12, 13, 4), (12, 16, 20)):
            pair = [(u+a, h+b) for a, b in LAYOUT["vertical"]]
            q = np.maximum.reduce([r*r-(ray[0]-a)**2-(ray[2]-b)**2 for a, b in pair])
            j = q >= 0
            g = ray[1][j]-np.sqrt(q[j])-onset(pair, r, 0, None)
            m = shift[j]
            base, t = solve(g, np.full_like(g, 2.))
            for limit in (2, 4, None):
                mask = m > 0
                if limit is not None:
                    mask &= run[j] <= limit
                k = threshold(g, m, mask, t)
                for factor in (1., .75, .5, .25, .1):
                    weights = np.where(mask, 2*factor, 2.)
                    c, _ = solve(g-m, weights)
                    shared = base if factor == 1 else solve(g, weights)[0]
                    if base > EPS and abs(base-c) > EPS:
                        assert (base > c) == (factor > k)
                    assert shared >= c-EPS
                    yield limit, factor, (base, c, shared, k)


def run():
    v = scan()
    print("cut height max_run stiffness exposed better worse newly_exposed gain shared_gain max_required")
    for cut, ht in product((1500, 1300, 1700), (25, 19)):
        rows = {}
        for limit, factor, row in trials(v, cut, ht):
            rows.setdefault((limit, factor), []).append(row)
        for (limit, factor), data in rows.items():
            assert len(data) == 126
            base, c, shared, k = np.array(data).T
            use = base > EPS
            print(cut, ht, limit or "all", factor, use.sum(), (base-c > EPS).sum(),
                  (c-base > EPS).sum(), ((~use) & (c > EPS)).sum(),
                  f"{(base-c).sum():.5f}", f"{(shared-c).sum():.5f}",
                  f"{max(0., k[use].max()):.5f}")


if __name__ == "__main__":
    run()

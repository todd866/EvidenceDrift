"""Which part of a brow map matters? See MARGINS.md for definitions."""

import sys
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csc_matrix
from curvature import GRID, maps, interpolate
from contactmap import learn, select, trials
from transfer import sources, arrest, BUDGET

CENTRES = [(u, h) for u in range(-20, 21, 5) for h in range(10, 31, 5)]


def margins(xy):
    labels = [np.unique(axis, return_inverse=True)[1] for axis in xy.T]
    n = len(xy)
    rows = np.r_[labels[0], labels[1] + labels[0].max() + 1]
    return csc_matrix((np.ones(n * 2), (rows, np.tile(np.arange(n), 2))))


def bound(matrix, high, w):
    totals = matrix @ high
    vals = []
    for sign in (1, -1):
        obj = sign * w * 1000
        sol = linprog(obj, A_eq=matrix, b_eq=totals, bounds=(0, 1), method="highs-ds")
        assert sol.success
        np.testing.assert_allclose(matrix @ sol.x, totals, atol=1e-8)
        # Dual lower bound for any equality multiplier, minimizing each box separately.
        dual = sol.eqlin.marginals
        cert = totals @ dual + np.minimum(obj - matrix.T @ dual, 0).sum()
        assert abs(cert - sol.fun) < 1e-6
        vals.append(w @ sol.x)
    assert vals[0] - 1e-8 <= high @ w <= vals[1] + 1e-8
    return vals


def movable(matrix, m):
    # Largest fraction of total advance that can change cells.
    x = np.where(m < 1e-8, 1.0, 0.0)
    partial = (m > 1e-8) & (m < 1 - 1e-8)
    assert partial.sum() <= 1
    best = 0.0
    for a in (x, x + partial):
        best = max(best, bound(matrix, m, a)[1] - a @ m)
    return best / m.sum()


def alternative(matrix, m):
    # A cycle can move a small amount without changing either set of sums.
    # A single partial cell gives only a two-edge return to itself.
    from scipy.sparse.csgraph import connected_components

    r, c = matrix.indices.reshape(-1, 2).T
    plus = m < 1 - 1e-8
    minus = m > 1e-8
    src = np.r_[r[plus], c[minus]]
    dst = np.r_[c[plus], r[minus]]
    n = matrix.shape[0]
    graph = csc_matrix((np.ones(len(src)), (src, dst)), shape=(n, n))
    _, labels = connected_components(graph, directed=True, connection="strong")
    return np.bincount(labels).max() > 2


def radial(xy, center):
    return select(-((xy - center) ** 2).sum(1), 0.2)


def side(ray, eye, record, area, fields):
    mask, training, xy = record
    matrix = margins(xy)
    w = np.zeros_like(training)
    high = np.stack(
        [select(interpolate(*fields, xy, setting)[3], 0.2) for setting in GRID]
    )
    radial_edits = np.stack([radial(xy, c) for c in CENTRES])
    matched = np.stack([radial(xy, np.average(xy, axis=0, weights=m)) for m in high])
    edits = np.vstack([high, matched, radial_edits])
    np.testing.assert_allclose(edits.mean(1), 0.2)
    gains = np.zeros(len(edits))
    for g, c, f, deriv, k, j in trials(ray, eye, 0, area, ("s18a45", "s18a135"), mask):
        w[j] += deriv[1]
        if c[1] <= 0 or not len(j):
            continue
        for i, move in enumerate(edits):
            shifted = g.copy()
            shifted[k] -= move[j]
            new, _, _ = arrest(shifted, area, 100, BUDGET)
            gains[i] += c[1] - new[1]
    bounds = np.array([bound(matrix, m, w) for m in high])
    freedom = np.array([movable(matrix, m) for m in high])
    assert all(
        alternative(matrix, m) == (v > 1e-8) for m, v in zip(high, freedom, strict=True)
    )
    return (
        freedom,
        np.column_stack(
            [bounds[:, 0], high @ w, bounds[:, 1], np.full(len(high), 0.2 * w.sum())]
        ),
        gains,
        radial_edits @ w,
    )


def report(path):
    fields = maps()
    examples = []
    for name, area, sides in sources(path):
        values = [
            side(ray, eye, rec, area, fields)
            for (ray, eye), rec in zip(sides, learn(sides, area), strict=True)
        ]
        freedom, table, all_gains, radial_g = [sum(a) for a in zip(*values)]
        shape, circle = all_gains[:27], all_gains[27:54]
        finite = np.r_[shape[0], circle[0], all_gains[54:]]
        print(
            name,
            "mean movable fraction reference, zero freedom both eyes, max mean",
            round(freedom[0] / 2, 6),
            (freedom < 1e-8).sum(),
            round(freedom.max() / 2, 6),
        )
        print(
            "finite compact beats shape, difference min median max",
            (circle > shape + 1e-8).sum(),
            *np.quantile(circle - shape, [0, 0.5, 1]).round(6),
        )
        low, chosen, upper, uniform = table.T
        print(name, "marginal minimum map maximum uniform", *table[0].round(6))
        print(
            "of 27: chosen beats uniform, minimum beats uniform, span below 1% of chosen",
            (chosen > uniform + 1e-8).sum(),
            (low > uniform + 1e-8).sum(),
            (upper - low < 0.01 * chosen).sum(),
        )
        print(
            "marginal span min median max",
            *np.quantile(upper - low, [0, 0.5, 1]).round(6),
        )
        print(
            "finite map, centred at map mean, median fixed, count above map, maximum fixed",
            *finite[:2].round(6),
            round(np.median(finite[2:]), 6),
            (finite[2:] > finite[0] + 1e-8).sum(),
            round(finite[2:].max(), 6),
        )
        print(
            "fixed above marginal map at reference, weakest, strongest",
            *(
                (radial_g[:, None] > chosen + 1e-8).sum(0)[i]
                for i in [0, chosen.argmin(), chosen.argmax()]
            ),
        )
        if name in ("atlas", "CT1500"):
            examples.append((table, finite, radial_g))
    (ta, fa, ra), (tb, fb, rb) = examples
    print("fixed beat both finite", sum((fa[2:] > fa[0]) & (fb[2:] > fb[0])))
    joint = ((ra[:, None] > ta[:, 1]) & (rb[:, None] > tb[:, 1])).sum(0)
    print("fixed beat both marginal min median max", *np.quantile(joint, [0, 0.5, 1]))


if __name__ == "__main__":
    report(sys.argv[1])

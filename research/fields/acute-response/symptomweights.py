"""Aggregate TBCRC049 robustness bounds. Requires adjacent symptomdims.py, SciPy."""

from contextlib import redirect_stdout
from io import StringIO
from fractions import Fraction as F
import numpy as np
from scipy.optimize import linprog

with redirect_stdout(StringIO()):
    from symptomdims import paired, complete


def changes(group, fill=None):
    return [
        [
            tuple(
                a - (b if b is not None else fill)
                for a, b in zip(v[0][2][:22], r[2][:22])
            )
            for r in v[1:]
        ]
        for v in group
    ]


def dot(a, b):
    return sum(x * y for x, y in zip(a, b, strict=True))


def linear(profile):
    totals = list(map(sum, zip(*profile)))
    plus = sum(max(x, 0) for x in totals)
    minus = sum(max(-x, 0) for x in totals)
    return float((plus - minus) / F(len(profile))), float(
        F(max(plus, minus), min(plus, minus))
    )


def best(ds):
    # Minimise R subject to 1 <= w <= R and sum_i max_t (d_it . w) <= 0.
    n = len(ds)
    mat = np.array(
        [np.r_[row, -np.eye(n)[i], 0] for i, d in enumerate(ds) for row in d]
        + [np.r_[np.zeros(22), np.ones(n), 0]]
        + [np.r_[row, np.zeros(n), -1] for row in np.eye(22)]
    )
    res = linprog(
        [0] * (22 + n) + [1],
        A_ub=mat,
        b_ub=np.zeros(len(mat)),
        bounds=[(1, None)] * 22 + [(None, None)] * n + [(1, None)],
    )
    assert res.success

    def rational(x):
        return F(float(x)).limit_denominator(1000000)

    w = list(map(rational, res.x[:22]))
    R = max(w)
    assert min(w) == 1 and sum(max(dot(row, w) for row in d) for d in ds) == 0

    # A convex combination of visits per person lower-bounds their maximum.
    # Recover exact probabilities from the first block of solver multipliers.
    p = iter(
        rational(x / res.ineqlin.marginals[-23]) for x in res.ineqlin.marginals[:-23]
    )
    z = [F(0)] * 22
    for d in ds:
        prob = [next(p) for _ in d]
        assert min(prob) >= 0 and sum(prob) == 1
        z = [a + dot(prob, col) for a, col in zip(z, zip(*d))]
    gain = sum(max(a, 0) for a in z)
    loss = sum(max(-a, 0) for a in z)
    assert gain == R * loss and loss > 0
    # A strict reversal also exists just beyond the tie.
    assert (
        sum(max(dot(row, [x + F(x == R, 10000) for x in w]) for row in d) for d in ds)
        < 0
    )
    return R


for fill in [None, *range(11)]:
    ds = changes(complete if fill is None else paired, fill)
    first = linear([d[0] for d in ds])
    last = linear([d[-1] for d in ds])
    avg = linear([[F(sum(col), len(col)) for col in zip(*d)] for d in ds])
    print(fill, first, last, avg, best(ds))

ds = changes(complete)
for k in range(2, max(map(len, ds)) + 1):
    subset = [d[:k] for d in ds]
    print(
        k,
        sum(len(d) >= k for d in ds),
        sum(max(map(sum, d)) for d in subset) / len(ds),
        best(subset),
    )

# Exact whole-visit relabelling diagnostic. Never shuffle items separately.
from collections import Counter
from math import prod

for k in (1, 2, 3, 4, 25):
    dist = Counter({0: 1})
    obs = 0
    for d in ds:
        levels = [0] + [-sum(row) for row in d[:k]]
        obs -= min(levels[1:])
        scores = Counter(
            a - min(levels[:j] + levels[j + 1 :]) for j, a in enumerate(levels)
        )
        updated = Counter()
        for x, m in dist.items():
            for y, n in scores.items():
                updated[x + y] += m * n
        dist = updated
    denom = sum(dist.values())
    assert denom == prod(1 + min(k, len(d)) for d in ds)
    print(
        "relabel",
        k,
        denom,
        obs / len(ds),
        sum(x * n for x, n in dist.items()) / denom / len(ds),
        sum(n for x, n in dist.items() if x >= obs) / denom,
    )

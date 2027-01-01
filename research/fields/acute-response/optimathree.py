"""Bound actual binary conflicts among three assays using OPTIMA prelim Tables 3 and 4."""

from fractions import Fraction
from itertools import combinations, product

N = 302
# high calls, missing calls
tests = {"Oncotype": (54, 1), "Prosigna": (103, 3), "MammaPrint": (115, 4)}
kappas = [44, 40, 53]  # in insertion-order pairs, hundredths


def feasible(a, b, k):
    ha, ma = a
    hb, mb = b
    for overlap in range(min(ma, mb) + 1):
        n = N - ma - mb + overlap
        for x in range(ha - mb + overlap, ha + 1):
            for y in range(hb - ma + overlap, hb + 1):
                for both in range(max(0, x + y - n), min(x, y) + 1):
                    d = x + y - 2 * both
                    kap = 1 - Fraction(d * n, x * (n - y) + y * (n - x))
                    if abs(kap - Fraction(k, 100)) <= Fraction(1, 200):
                        yield n, x, y, both, d


ranges = []
for (i, j), k in zip(combinations(tests, 2), kappas, strict=True):
    options = list(feasible(tests[i], tests[j], k))
    ds = [r[-1] for r in options]
    ranges.append((min(ds), max(ds)))
    print(i, j, len(ds), ranges[-1])
low, high = map(sum, zip(*ranges))
missing = sum(m for h, m in tests.values())
for p in product([0, 1, None], repeat=3):
    d = sum(x != y for x, y in combinations(p, 2) if None not in (x, y))
    assert d <= 2 * int(0 in p and 1 in p) <= d + p.count(None)
bounds = ((low + 1) // 2, (high + missing) // 2)
print("pair conflicts", low, high, "tumours", bounds)

# Cross-check with a joint integer model. One variable per pattern and
# one selector per possible two-way table for each pair.
import numpy as np
from scipy.optimize import Bounds, LinearConstraint, milp

pats = list(product([0, 1, None], repeat=3))
choices = [
    list(feasible(tests[i], tests[j], k))
    for (i, j), k in zip(combinations(tests, 2), kappas, strict=True)
]
width = len(pats) + sum(map(len, choices))
A = []
b = []


def add(values, rhs, off=0, coef=()):
    line = np.zeros(width, dtype=int)
    line[: len(pats)] = values
    line[off : off + len(coef)] = coef
    A.append(line)
    b.append(rhs)


add([1] * len(pats), N)
for i, (h, m) in enumerate(tests.values()):
    for label, num in [(1, h), (None, m)]:
        add([p[i] == label for p in pats], num)

off = len(pats)
for (i, j), opts in zip(combinations(range(3), 2), choices, strict=True):
    add([0] * len(pats), 1, off, [1] * len(opts))
    for k in range(4):
        vals = [
            int(
                None not in (p[i], p[j])
                and (True, p[i] == 1, p[j] == 1, p[i] == p[j] == 1)[k]
            )
            for p in pats
        ]
        add(vals, 0, off, [-r[k] for r in opts])
    off += len(opts)
A = np.asarray(A)
objective = np.zeros(width, dtype=int)
objective[: len(pats)] = [0 in p and 1 in p for p in pats]
for sign in (1, -1):
    res = milp(
        sign * objective,
        integrality=1,
        bounds=Bounds(0, N),
        constraints=LinearConstraint(A, b, b),
        options={"mip_rel_gap": 0.0, "time_limit": 10},
    )
    assert res.success
    x = np.rint(res.x).astype(int)
    assert (x >= 0).all() and np.array_equal(A @ x, b)
    # Recompute Cohen kappa from the four cells independently.
    for (i, j), k in zip(combinations(range(3), 2), kappas, strict=True):
        a, c, d, e = [
            sum(w for p, w in zip(pats, x[:27], strict=True) if (p[i], p[j]) == pair)
            for pair in product([0, 1], repeat=2)
        ]
        n = int(a + c + d + e)
        pe = Fraction(int((a + c) * (a + d) + (d + e) * (c + e)), n * n)
        assert abs(
            (Fraction(int(a + e), n) - pe) / (1 - pe) - Fraction(k, 100)
        ) <= Fraction(1, 200)
    print("joint optimum", objective @ x)

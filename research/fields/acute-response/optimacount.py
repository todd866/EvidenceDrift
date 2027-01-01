"""OPTIMA prelim, JNCI doi 10.1093/jnci/djw050. Aggregate consistency check."""

from itertools import product
from fractions import Fraction

# Table 5 order: Oncotype DX, Prosigna, MammaPrint, IHC4, IHC4-AQUA.
rows = {
    4: (119, 119, 119, 119, 119),
    3: (84, 77, 73, 67, 75),
    2: (54, 52, 47, 36, 33),
    1: (31, 33, 34, 25, 27),
    0: (13, 18, 25, 10, 17),
    None: (1, 3, 4, 45, 31),
}
n = 302
assert all(sum(col) == n for col in zip(*rows.values()))


def encode(pattern):
    return tuple(None if t is None else pattern.count(t) - 1 for t in pattern)


def occupied(row):
    return sum(Fraction(1, k + 1) for k in row if k is not None)


patterns = list(product((None, 0, 1), repeat=5))
for p in patterns:
    assert occupied(encode(p)) == len(set(p) - {None})

blocks = {k: Fraction(sum(v), k + 1) for k, v in rows.items() if k is not None}
assert all(x.denominator == 1 for x in blocks.values())
total = sum(blocks.values())
assert total == 445
print("groups by size", {k + 1: int(v) for k, v in blocks.items()})
for empty in range(min(rows[None]) + 1):
    both = total - (n - empty)
    print(
        "no calls, mixed, one category with missing",
        empty,
        both,
        n - empty - both - blocks[4],
    )

# Independently check feasibility with integer counts of the 243 possible patterns.
# Include Table 3 high calls, the reported all-high count, and at least 236
# complete risk panels (all tests including subtype available in 236).
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds

features = []
rhs = []
for k, counts in rows.items():
    for col, num in enumerate(counts):
        features.append([encode(p)[col] == k for p in patterns])
        rhs.append(num)
for col, num in enumerate([54, 103, 115, 72, 55 + 49]):
    features.append([p[col] == 1 for p in patterns])
    rhs.append(num)
features.append([p == (1,) * 5 for p in patterns])
rhs.append(26)
a = np.asarray(features, dtype=int)
complete = np.asarray([None not in p for p in patterns], dtype=int)
mixed = np.asarray([0 in p and 1 in p for p in patterns], dtype=int)
for sign in (1, -1):
    sol = milp(
        sign * mixed,
        integrality=1,
        bounds=Bounds(0, n),
        constraints=[LinearConstraint(a, rhs, rhs), LinearConstraint(complete, 236, n)],
        options={"time_limit": 15, "mip_rel_gap": 0.0},
    )
    assert sol.success
    x = np.rint(sol.x).astype(int)
    assert (x >= 0).all() and x.sum() == n and complete @ x >= 236
    assert np.array_equal(a @ x, rhs)
    assert mixed @ x == (143 if sign == 1 else 144)
    print("feasible conflict total", mixed @ x)

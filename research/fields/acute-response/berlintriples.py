"""Aggregate bounds for five functioning scales, Mendeley Data v4."""

from zipfile import ZipFile
from io import BytesIO
from subprocess import check_output
import openpyxl, hashlib
from collections import Counter
from itertools import combinations, product
import numpy as np
from scipy.optimize import linprog

z = ZipFile(
    BytesIO(
        check_output(
            [
                "curl",
                "-fsSL",
                "--max-time",
                "60",
                "https://data.mendeley.com/public-api/zip/wrhr5862cb/download/4",
            ]
        )
    )
)
b = z.read("wrhr5862cb-4/Data_PROM_Baseline_updateCF.xlsx")
assert (
    hashlib.sha256(b).hexdigest()
    == "695b817701e710525888b82131a10fc93c3c7a5e5b8f28e39fea1edcbb5c27e9"
)
s = openpyxl.load_workbook(BytesIO(b), read_only=True, data_only=True).active
it = iter(s.values)
cols = next(it)
assert cols[37] == "diagnosis" and cols[44:59] == tuple(
    "ql pf rf ef cf sf fa nv pa dy sl ap co di fi".split()
)
records = [
    (r[37], r[44:59])
    for r in it
    if all(type(t) in (int, float) and 0 <= t <= 100 for t in r[44:59])
]
assert Counter(k for k, _ in records) == {1: 668, 2: 61, 3: 270, 4: 479}

cuts = (83, 58, 71, 75, 58)


from fractions import Fraction
from math import ceil

indices = range(5)
labels = ["physical", "role", "emotional", "cognitive", "social"]
triples = list(combinations(indices, 3))
patterns = list(product((0, 1), repeat=5))
features = [s for d in range(3) for s in combinations(indices, d)] + triples
A = np.array([[int(all(row[i] for i in sub)) for row in patterns] for sub in features])
goal = np.array([int(sum(r) >= 3) for r in patterns])


def group(ids):
    freq = Counter(
        tuple(int(t < c) for t, c in zip(r[1:6], cuts)) for k, r in records if k in ids
    )
    x = np.array([freq[r] for r in patterns])
    return A @ x


left = group([1, 2])
right = group([4])


def limit(target, mask, sign):
    idx = list(range(16)) + [16 + i for i in mask]
    a, b = A[idx], target[idx]
    c = sign * goal
    lp = linprog(c, A_eq=a, b_eq=b, bounds=(0, None), method="highs")
    assert lp.success
    y = [Fraction(float(x)).limit_denominator(10000) for x in lp.eqlin.marginals]
    z = [int(ci) - sum(q * int(t) for q, t in zip(y, col)) for ci, col in zip(c, a.T)]
    bound = ceil(sum(q * int(t) for q, t in zip(y, b)) + min(0, min(z)) * int(b[0]))
    x = np.rint(lp.x).astype(int)
    if not (min(x) >= 0 and np.array_equal(a @ x, b)):
        ip = linprog(c, A_eq=a, b_eq=b, bounds=(0, None), integrality=1)
        assert ip.success
        x = np.rint(ip.x).astype(int)
    assert min(x) >= 0 and np.array_equal(a @ x, b)
    return (sign * bound, int(goal @ x))


def evaluate(mask):
    lo, wlo = limit(left, mask, 1)
    hi, whi = limit(right, mask, -1)
    sep = lo * 479 > hi * 729
    rev = wlo * 479 < whi * 729
    return lo, hi, wlo, whi, sep, rev


for d in range(11):
    results = {m: evaluate(m) for m in combinations(range(10), d)}
    print(d, Counter((bool(r[-2]), bool(r[-1])) for r in results.values()), flush=True)
    if d <= 1:
        for m, v in results.items():
            print([triples[i] for i in m], tuple(map(int, v)))


assert (left[21], right[21]) == (60, 22) and features[21] == (0, 3, 4)
for offset in (0, 6, 7):
    a = left.copy()
    b = right.copy()
    a[21] += offset
    b[21] -= offset
    x = limit(a, [5], 1)
    y = limit(b, [5], -1)
    print("offset", offset, x, y)
    assert x[0] == x[1] and y[0] == y[1]
    assert (x[1] * 479 > y[1] * 729) == (offset <= 6)


# Match the inputs to the two Lean inequalities.
def check_counts(b, expected):
    for f, n in expected.items():
        assert b[features.index(f)] == n


check_counts(
    left,
    {
        (3,): 227,
        (4,): 160,
        (0, 3): 118,
        (0, 4): 84,
        (2, 3): 204,
        (2, 4): 151,
        (3, 4): 103,
    },
)
check_counts(
    right,
    {
        (1,): 39,
        (4,): 44,
        (0, 1): 27,
        (0, 3): 47,
        (0, 4): 26,
        (1, 2): 28,
        (1, 3): 26,
        (1, 4): 16,
        (2, 4): 40,
        (3, 4): 30,
    },
)

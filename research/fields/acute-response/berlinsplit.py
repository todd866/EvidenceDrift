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
assert (
    cols[1] == "age"
    and cols[37] == "diagnosis"
    and cols[44:59] == tuple("ql pf rf ef cf sf fa nv pa dy sl ap co di fi".split())
)
records = [
    (r[37], r[44:59], r[1])
    for r in it
    if all(type(t) in (int, float) and 0 <= t <= 100 for t in r[44:59])
]
assert Counter(k for k, _, _ in records) == {1: 668, 2: 61, 3: 270, 4: 479}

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


def limit(target, mask, sign):
    idx = list(range(16)) + [16 + i for i in mask]
    a, b = A[idx], target[idx]
    c = sign * goal
    lp = linprog(
        c, A_eq=a, b_eq=b, bounds=(0, None), method="highs", options={"threads": 1}
    )
    assert lp.success
    y = [Fraction(float(x)).limit_denominator(10000) for x in lp.eqlin.marginals]
    z = [int(ci) - sum(q * int(t) for q, t in zip(y, col)) for ci, col in zip(c, a.T)]
    bound = ceil(sum(q * int(t) for q, t in zip(y, b)) + min(0, min(z)) * int(b[0]))
    x = np.rint(lp.x).astype(int)
    if not (min(x) >= 0 and np.array_equal(a @ x, b)):
        ip = linprog(
            c, A_eq=a, b_eq=b, bounds=(0, None), integrality=1, options={"threads": 1}
        )
        assert ip.success
        x = np.rint(ip.x).astype(int)
    assert min(x) >= 0 and np.array_equal(a @ x, b)
    return (sign * bound, int(goal @ x))


from random import Random
from statistics import median

options = [()] + [(i,) for i in range(10)]


def assess(groups):
    totals = []
    for g in groups:
        x = np.bincount([v for age, v in g], minlength=32)
        totals.append(A @ x)
    n, m = map(len, groups)
    truth = (
        sum(int(goal[v]) for age, v in groups[0]) * m
        - sum(int(goal[v]) for age, v in groups[1]) * n
    )
    bounds = []
    attainable = []
    for mask in options:
        l, wl = limit(totals[0], mask, 1)
        h, wh = limit(totals[1], mask, -1)
        bounds.append(l * m - h * n)
        attainable.append(wl * m - wh * n)
    assert all(x <= y <= truth for x, y in zip(bounds, attainable))
    return truth, bounds, attainable, n * m


def choose(a):
    return max(range(1, 11), key=lambda k: a[1][k])


def verify(train, test):
    k = choose(train)
    b = test[1]
    w = test[2]
    return dict(
        triple=k - 1,
        train_ok=int(train[1][k] > 0),
        actual=int(test[0] > 0),
        pairs=int(b[0] > 0),
        chosen=int(b[k] > 0),
        reversed=int(w[k] < 0),
        oracle=int(max(b) > 0),
        random=sum(x > 0 for x in b[1:]),
        retrospective=int(b[6] > 0),
        gain=int(b[k] > 0 >= b[0]),
        unique=int(
            max(train[1][1:]) == train[1][k] and train[1][1:].count(train[1][k]) == 1
        ),
        unresolved=int(b[k] <= 0 <= w[k]),
        no_option=int(max(w[1:]) < 0),
        gap=100 * b[k] / test[3],
    )


groups = [
    [
        (age, patterns.index(tuple(int(t < c) for t, c in zip(r[1:6], cuts))))
        for k, r, age in records
        if k in ids
    ]
    for ids in [(1, 2), (4,)]
]
assert all(isinstance(a, (float, int)) and 0 < a < 130 for g in groups for a, v in g)
ages = [
    assess([[(a, v) for a, v in g if (a < 60) == young] for g in groups])
    for young in (True, False)
]
for a, b in (ages, ages[::-1]):
    print("age train", a, "test", verify(a, b), flush=True)

runs = []
for seed in range(100):
    rng = Random(20270102 + seed)
    tr = []
    te = []
    for group0 in groups:
        g = group0.copy()
        rng.shuffle(g)
        tr.append(g[: len(g) // 2])
        te.append(g[len(g) // 2 :])
    runs.append(verify(assess(tr), assess(te)))
print("training choices", Counter(x["triple"] for x in runs))
print(
    "totals",
    {k: sum(x[k] for x in runs) for k in runs[0] if k not in ("triple", "gap")},
)
print("median lower bound (pp)", median(x["gap"] for x in runs))
print(
    "train success and test success",
    Counter((x["train_ok"], x["chosen"]) for x in runs),
)
from scipy.stats import fisher_exact


def rate(xs):
    return Fraction(sum(xs), len(xs))


def parts(cut):
    return [
        [[int(goal[v]) for a, v in g if (a < cut) == young] for g in groups]
        for young in (True, False)
    ]


for cut in (50, 55, 60, 65):
    for xs in parts(cut):
        print(
            "age split",
            cut,
            [(sum(x), len(x)) for x in xs],
            float(rate(xs[0]) - rate(xs[1])),
            fisher_exact([[sum(x), len(x) - sum(x)] for x in xs]).pvalue,
        )


def gap(w, parts):
    return (1 - w) * parts[0] + w * parts[1]


fixed = [Fraction(int(bounds[6]), denom) for truth, bounds, possible, denom in ages]
actual = [Fraction(truth, denom) for truth, bounds, possible, denom in ages]
assert all(bounds[6] == possible[6] for truth, bounds, possible, denom in ages)
print("critical share", float(fixed[0] / (fixed[0] - fixed[1])))
for w in [Fraction(28, 479), Fraction(295, 1208), Fraction(267, 729), Fraction(1, 2)]:
    print(
        "older share, observed gap, attainable minimum",
        float(w),
        float(gap(w, actual)),
        float(gap(w, fixed)),
    )

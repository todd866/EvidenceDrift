"""Fixed-target colon audit. Supply survival/colon CSV."""

import csv, sys, hashlib, itertools
from pathlib import Path
from collections import Counter
import numpy as np
from scipy.optimize import milp, Bounds, LinearConstraint
from scipy.sparse import csc_matrix

path = Path(sys.argv[1])
assert (
    hashlib.sha256(path.read_bytes()).hexdigest()
    == "6f3472a64f696e3195daa198f054180c3e4c66408f7fb8c548c6f4c7b8f898ee"
)
with path.open() as f:
    rows = [r for r in csv.DictReader(f) if r["etype"] == "2" and r["rx"] != "Lev"]
assert len(rows) == len({r["id"] for r in rows}) == 619
allnames = [
    "age65",
    "sex",
    "node4",
    "obstruct",
    "adhere",
    "surg",
    "perfor",
    "extent",
    "differ",
    "nodes",
    "age",
]
arms = ["Lev+5FU", "Obs"]
keys = list(itertools.product([0, 1], repeat=3))


def features(r, d):
    return tuple(
        [int(int(r["age"]) >= 65)] + [int(r[k]) if r[k] else -1 for k in names[1:d]]
    )


def tables(d, arm):
    group = Counter()
    deaths = Counter()
    unknown = Counter()
    for r in rows:
        if r["rx"] != arm:
            continue
        k = features(r, d)
        group[k] += 1
        if int(r["time"]) <= 1095 and r["status"] == "1":
            deaths[k] += 1
        if int(r["time"]) < 1095 and r["status"] == "0":
            unknown[k] += 1
    return group, deaths, unknown


def possibilities(d, arm):
    group, deaths, unknown = tables(d, arm)
    pats = sorted(group)
    n, y, u = [np.array([z[k] for k in pats]) for z in (group, deaths, unknown)]
    coarse = np.array([[int(p[:3] == k) for p in pats] for k in keys])
    rows = []
    cols = []
    for i, j in itertools.combinations(range(d), 2):
        lookup = {}
        for idx, p in enumerate(pats):
            rows.append(lookup.setdefault((p[i], p[j]), len(rows)))
            cols.append(idx)
    _, idx = np.unique(rows, return_inverse=True)
    A = csc_matrix((np.ones(len(cols)), (idx, cols)), shape=(max(idx) + 1, len(pats)))
    parity = np.array([(-1) ** sum(k) for k in keys])
    cap = coarse @ (n - u)
    start = coarse @ y
    solutions = {}
    for shift in range(-int(cap.max()), int(cap.max()) + 1):
        target = start + shift * parity
        if np.any(target < 0) or np.any(target > cap):
            continue
        result = milp(
            np.zeros(len(pats)),
            integrality=1,
            bounds=Bounds(0, n - u),
            constraints=[
                LinearConstraint(A, A @ y, A @ y),
                LinearConstraint(coarse, target, target),
            ],
            options={"time_limit": 10},
        )
        if result.status == 2:
            continue
        assert result.success, result.message
        x = np.rint(result.x).astype(int)
        assert np.all((0 <= x) & (x <= n - u)) and np.array_equal(coarse @ x, target)
        # Independent direct comparison including all observed category pairs.
        for i, j in itertools.combinations(range(d), 2):

            def counts(values):
                out = Counter()
                for p, v in zip(pats, values):
                    out[p[i], p[j]] += int(v)
                return out

            assert counts(x) == counts(y)
        solutions[shift] = target
    assert 0 in solutions
    return coarse @ n, coarse @ u, solutions, A.shape[0]


def support(d):
    a, b = [tables(d, r)[0] for r in arms]
    total = a + b
    return (
        len(total),
        sum(v for k, v in total.items() if not a[k] or not b[k]),
        sum(v for k, v in total.items() if min(a[k], b[k]) >= 5),
    )


def run(nameset):
    global names
    names = nameset
    d = len(names)
    print("columns", names)
    print(d, names[d - 1], support(d), flush=True)

    outs = [possibilities(d, arm) for arm in arms]
    (na, ua, a, ra), (nb, ub, b, rb) = outs
    current = (set(a), set(b))

    print("margin cells", ra, rb, "feasible shifts", sorted(a), sorted(b))
    for impute in [0, 1]:
        delta = np.array(
            [
                (x + impute * ua) * nb - (z + impute * ub) * na
                for x, z in itertools.product(a.values(), b.values())
            ]
        )
        mixed = (delta.min(0) < 0) & (delta.max(0) > 0)
        print(
            "impute, tables, ambiguous people",
            impute,
            len(delta),
            sum((na + nb)[mixed]),
            flush=True,
        )
    return current


last = None
for d in range(3, len(allnames) + 1):
    current = run(allnames[:d])
    if last:
        assert all(t <= s for t, s in zip(current, last))
    last = current
for d in (3, 7, 9):
    for extra in [["nodes"], ["age"], ["nodes", "age"]]:
        if d == 9 and "nodes" in extra:
            continue
        subset = run(allnames[:d] + extra)
        if d == 3 and extra == ["age"]:
            exact_age = subset

# Independent age-only calculation. Keep age-65 split, refine it into bins.
# In each bin the only move preserves sex and node margins by adding
# (+t,-t,-t,+t) in 00,01,10,11 order. The two broad bands must cancel.
from random import Random


def age_ranges(arm, width, rng=None):
    by = {}
    for r in rows:
        if r["rx"] != arm:
            continue
        age = int(r["age"])
        if int(r["time"]) < 1095 and r["status"] == "0":
            continue
        by.setdefault((age >= 65, int(r["sex"]) * 2 + int(r["node4"])), []).append(
            ((age - 65) // width, int(int(r["time"]) <= 1095 and r["status"] == "1"))
        )
    bins = {}
    for (band, j), vals in sorted(by.items()):
        ages = [a for a, y in vals]
        if rng:
            rng.shuffle(ages)
        for a, (_, y) in zip(ages, vals):
            x = bins.setdefault((band, a), [[0, 0] for _ in range(4)])
            x[j][y] += 1
    sums = [[0, 0], [0, 0]]
    for (band, a), v in bins.items():
        for sign in range(2):
            sums[band][sign] += min(v[j][sign ^ (j in (1, 2))] for j in range(4))
    return set(range(-min(sums[0][1], sums[1][0]), 1 + min(sums[0][0], sums[1][1])))


def count_age(width, rng=None):
    a, b = [age_ranges(r, width, rng) for r in arms]
    return len(a) * len(b)


assert tuple(age_ranges(r, 1) for r in arms) == exact_age
rng = Random(29101)
for width in [10, 5, 2, 1]:
    obs = count_age(width)
    sims = Counter(count_age(width, rng) for _ in range(999))
    print(
        "years, observed, shuffled median, <= observed, fully determined",
        width,
        obs,
        np.median(list(sims.elements())),
        sum(v for k, v in sims.items() if k <= obs),
        sims[1],
    )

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
from scipy.sparse import coo_matrix

cuts = (83, 58, 71, 75, 58)


def burden(x):
    return sum(t < c for t, c in zip(x, cuts))


def distribution(data):
    return [sum(burden(x) >= k for x in data) for k in range(1, 6)]


def margins(data, idx):
    return Counter(tuple(r[i] for i in idx) for r in data)


def vary(data, j):
    # Hold four domain scores together and change the fifth assignment.
    rest = tuple(i for i in range(5) if i != j)
    keys = [rest] + [(i, j) for i in rest]
    totals = {(idx, x): n for idx in keys for x, n in margins(data, idx).items()}
    pos = {k: i for i, k in enumerate(totals)}
    levels = sorted(set(r[j] for r in data))

    def expand(x, t):
        return x[:j] + (t,) + x[j:]

    candidates = []
    rr = []
    cc = []
    for x in sorted(margins(data, rest)):
        for t in levels:
            r = expand(x, t)
            z = [(idx, tuple(r[i] for i in idx)) for idx in keys]
            if all(k in pos for k in z):
                rr.extend(pos[k] for k in z)
                cc.extend([len(candidates)] * len(z))
                candidates.append(r)
    A = coo_matrix(
        (np.ones(len(rr)), (rr, cc)), shape=(len(pos), len(candidates))
    ).tocsc()
    rhs = list(totals.values())
    goal = np.array([int(burden(r) >= 3) for r in candidates])
    for sign in [1, -1]:
        res = linprog(
            sign * goal,
            A_eq=A,
            b_eq=rhs,
            bounds=(0, None),
            integrality=1,
            options={"time_limit": 45, "mip_rel_gap": 0, "threads": 1},
        )
        assert res.success and res.x is not None
        sol = np.rint(res.x).astype(int)
        alt = [r for r, n in zip(candidates, sol) for _ in range(n)]
        assert min(sol) >= 0 and len(alt) == len(data)
        for idx in [rest, *combinations(range(5), 2)]:
            assert margins(alt, idx) == margins(data, idx)
        print(j, sign, res.success, distribution(alt), flush=True)


from fractions import Fraction
from math import ceil


def check(data, binary, sign):
    if binary:
        data = [tuple(0 if x < c else 100 for x, c in zip(r, cuts)) for r in data]
    keys = list(combinations(range(5), 2))
    totals = {(idx, x): n for idx in keys for x, n in margins(data, idx).items()}
    pos = {k: i for i, k in enumerate(totals)}
    candidates = []
    rr = []
    cc = []
    for r in product(*(sorted(set(x)) for x in zip(*data))):
        z = [(idx, tuple(r[i] for i in idx)) for idx in keys]
        if all(k in pos for k in z):
            rr.extend(pos[k] for k in z)
            cc.extend([len(candidates)] * len(z))
            candidates.append(r)
    A = coo_matrix(
        (np.ones(len(rr)), (rr, cc)), shape=(len(pos), len(candidates))
    ).tocsc()
    rhs = list(totals.values())
    goal = np.array([int(burden(r) >= 3) for r in candidates])
    res = linprog(
        sign * goal,
        A_eq=A,
        b_eq=rhs,
        bounds=(0, None),
        integrality=int(binary),
        options={"threads": 1, "mip_rel_gap": 0},
    )
    assert res.success
    if binary:
        counts = np.rint(res.x).astype(int)
        assert min(counts) >= 0
        alt = [r for r, n in zip(candidates, counts) for _ in range(n)]
        assert all(margins(data, pair) == margins(alt, pair) for pair in keys)
        return distribution(alt)[2]
    # Every feasible row selects 10 dual coefficients. Any excess over
    # its signed objective costs at most that excess per participant.
    y = [Fraction(float(x)).limit_denominator(100000) for x in res.eqlin.marginals]
    excess = max(
        sum(y[i] for i in rr[j * 10 : (j + 1) * 10]) - sign * int(c)
        for j, c in enumerate(goal)
    )
    lower = sum(x * n for x, n in zip(y, rhs)) - len(data) * max(0, excess)
    return sign * ceil(lower)


for group, sign in [((1, 2), 1), ((4,), -1), ((3,), -1)]:
    data = [r[1:6] for k, r in records if k in group]
    print("group, size, observed", group, len(data), distribution(data), flush=True)
    print("domain counts", [sum(x[i] < c for x in data) for i, c in enumerate(cuts)])
    vary(data, 3)
    bound = check(data, False, sign)
    example = check(data, True, sign)
    binary_data = [tuple(0 if x < c else 100 for x, c in zip(r, cuts)) for r in data]
    assert check(binary_data, False, sign) == example
    print("full score bound, binary example", bound, example, flush=True)
    if sign == 1:
        low = Fraction(bound, len(data))
        trial = Fraction(example, len(data))
    else:
        print(
            "guaranteed gap, possible binary gap",
            low - Fraction(bound, len(data)),
            trial - Fraction(example, len(data)),
            flush=True,
        )

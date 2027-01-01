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
rows = [r[44:59] for r in it if r[37] == 1]
assert len(rows) == 778
rows = [r for r in rows if all(type(t) in (int, float) and 0 <= t <= 100 for t in r)]
assert len(rows) == 668


def profile(bits):
    return [1, *bits, *(a * b for a, b in combinations(bits, 2))]


def witness(flags, order, hold):
    if not hold:
        flags = [r[:5] for r in flags]
    from collections import defaultdict
    from scipy.sparse import coo_matrix

    groups = defaultdict(list)
    for row in flags:
        groups[row[5:]].append(row[:5])
    fixed = []
    candidates = []
    rr = []
    cc = []
    vv = []
    rhs = []
    for extra, group in groups.items():
        if len(group) < 2:
            fixed.extend(t + extra for t in group)
            continue
        pos = len(rhs)

        def subset_features(b):
            return [
                int(all(b[i] for i in ix))
                for d in range(order)
                for ix in combinations(range(5), d)
            ]

        rhs.extend(map(sum, zip(*(subset_features(b) for b in group))))
        for b in product(*(sorted(set(x)) for x in zip(*group))):
            for i, x in enumerate(subset_features(b)):
                if x:
                    rr.append(pos + i)
                    cc.append(len(candidates))
                    vv.append(x)
            candidates.append(b + extra)
    for ix in combinations(range(5), order):
        for k, b in enumerate(candidates):
            if all(b[i] for i in ix):
                rr.append(len(rhs))
                cc.append(k)
                vv.append(1)
        rhs.append(
            sum(all(r[i] for i in ix) for r in flags)
            - sum(all(r[i] for i in ix) for r in fixed)
        )
    A = coo_matrix((vv, (rr, cc)), shape=(len(rhs), len(candidates))).tocsc()
    total = np.sum([profile(r) for r in flags], axis=0)
    count = np.array([int(sum(r[:5]) >= 3) for r in candidates])
    ans = []
    for sign in [1, -1]:
        res = linprog(
            sign * count,
            A_eq=A,
            b_eq=rhs,
            integrality=1,
            bounds=(0, None),
            options={"time_limit": 15, "mip_rel_gap": 0},
        )
        assert res.x is not None
        sol = np.rint(res.x).astype(int)
        assert min(sol) >= 0 and np.array_equal(A @ sol, rhs)
        alt = fixed + [r for r, n in zip(candidates, sol) for _ in range(n)]
        assert np.array_equal(np.sum([profile(r) for r in alt], axis=0), total)
        for ix in combinations(range(5), order - 1):

            def joint(data):
                return Counter((r[5:], tuple(r[i] for i in ix)) for r in data)

            assert joint(alt) == joint(flags)
        for ix in combinations(range(5), order):

            def joint_only(data):
                return Counter(tuple(r[i] for i in ix) for r in data)

            assert joint_only(alt) == joint_only(flags)
        ans.append((sum(sum(r[:5]) >= 3 for r in alt), res.success))
    assert all(ok for _, ok in ans)
    print(
        "fixed context" if hold else "functioning only", "order", order, ans, flush=True
    )


for threshold in [25, 0, 50]:
    flags = [
        tuple(
            int((100 - t if j < 6 else t) > threshold + 1e-6) for j, t in enumerate(r)
        )
        for r in rows
    ]
    flags = [(*r[1:6], r[0], *r[6:]) for r in flags]
    print(
        "threshold, actual", threshold, sum(sum(r[:5]) >= 3 for r in flags), flush=True
    )
    for hold in (False, True):
        for order in (2, 3, 4):
            witness(flags, order, hold)

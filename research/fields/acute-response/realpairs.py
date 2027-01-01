"""Count bounds from real symptom overlaps. Print only aggregate ranges."""

from contextlib import redirect_stdout
from io import StringIO
from itertools import combinations
from collections import Counter
from fractions import Fraction
from math import lcm


def restrictions(g):
    a = [[Fraction(int(x)) for x in row] for row in g]
    pivots = []
    for j in range(len(a)):
        i = len(pivots)
        r = next((k for k in range(i, len(a)) if a[k][j]), None)
        if r is None:
            continue
        a[i], a[r] = a[r], a[i]
        a[i] = [x / a[i][j] for x in a[i]]
        for k in range(len(a)):
            if k != i and a[k][j]:
                a[k] = [x - a[k][j] * y for x, y in zip(a[k], a[i])]
        pivots.append(j)
    out = {}
    for j in range(len(a)):
        if j in pivots:
            continue
        col = [Fraction(0)] * len(a)
        col[j] = Fraction(1)
        for i, p in enumerate(pivots):
            col[p] = -a[i][j]
        mult = lcm(*(x.denominator for x in col))
        vec = [int(mult * x) for x in col]
        assert all(sum(int(x) * y for x, y in zip(row, vec)) == 0 for row in g)
        out[j - 1] = vec[: j + 1]
    return out


import numpy as np
from scipy.optimize import linprog

with redirect_stdout(StringIO()):
    from symptomdims import complete


def bounds(rows, target, auxiliary=False):
    n, p = len(rows), len(rows[0])
    pairs = list(combinations(range(p), 2))

    def features(row):
        return (1, *row, *(row[i] * row[j] for i, j in pairs))

    total = np.sum([features(r) for r in rows], axis=0)
    # Absent pair cells can never contribute positive mass.
    possible = {(i, j): {(x[i], x[j]) for x in rows} for i, j in pairs}
    X = np.array([(1, *r) for r in rows])
    rules = restrictions(X.T @ X)
    patterns = [()]
    for j in range(p):
        patterns = [
            r + (b,)
            for r in patterns
            for b in (0, 1)
            if (j not in rules or sum(x * y for x, y in zip((1, *r, b), rules[j])) == 0)
            and all((r[i], b) in possible[i, j] for i in range(j))
        ]
    A = np.array([features(r) for r in patterns]).T
    sizes = np.array([sum(r[target]) for r in patterns])

    def endpoint(k, sign):
        c = sign * (sizes >= k)
        res = linprog(
            c, A_eq=A, b_eq=total, bounds=(0, None), method="highs", integrality=1
        )
        assert res.success
        sol = np.rint(res.x).astype(int)
        assert (sol >= 0).all() and np.array_equal(A @ sol, total)
        # Exact lower certificate for the integer minimum. A residual
        # dual violation can cost at most n times its maximum.
        dual = linprog(c, A_eq=A, b_eq=total, bounds=(0, None), method="highs")
        assert dual.success
        scale = 10**6
        y = [int(round(x * scale)) for x in dual.eqlin.marginals]
        violation = max(
            0,
            max(
                sum(t * z for t, z in zip(y, features(r))) - int(ci) * scale
                for r, ci in zip(patterns, c)
            ),
        )
        lower = sum(t * int(z) for t, z in zip(y, total)) - n * violation
        if lower <= (int(sol @ c) - 1) * scale:
            # Additional single-item runs can have an integrality gap.
            assert auxiliary and p == 7 and res.mip_gap == 0
            print("integer solver certificate only", k, sign)
        return int(sign * (sol @ c))

    out = []
    for k in range(1, len(rows[0][target]) + 1):
        obs = sum(sum(x[target]) >= k for x in rows)
        lo, hi = endpoint(k, 1), endpoint(k, -1)
        assert lo <= obs <= hi
        out.append((lo, obs, hi))
    return out


if __name__ == "__main__":
    for time in ("first", "last", "ever"):
        for jump in [1, 2]:
            for start, end in [(22, 28), (0, 13), (0, 22), (0, 28)]:
                rows = []
                for v in complete:
                    visits = {"first": v[1:2], "last": v[-1:], "ever": v[1:]}[time]
                    rows.append(
                        tuple(
                            int(max(r[2][j] for r in visits) - v[0][2][j] >= jump)
                            for j in range(start, end)
                        )
                    )
                out = bounds(rows, slice(None))
                print(
                    time,
                    jump,
                    end - start,
                    sum(lo != hi for lo, o, hi in out),
                    [(i + 1, t) for i, t in enumerate(out) if t[0] != t[2]],
                )
                if end - start == 28:
                    more = bounds(rows, slice(22, 28))
                    assert all(lo == hi for lo, obs, hi in more)
                    print("joint interference resolved", len(more))
                    missing = []
                    for i in range(22):
                        subset = [(r[i], *r[22:]) for r in rows]
                        one = bounds(subset, slice(1, None), auxiliary=True)
                        missing.append(sum(lo != hi for lo, obs, hi in one))
                    print(
                        "unresolved cutoffs after adding one symptom",
                        dict(Counter(missing)),
                    )

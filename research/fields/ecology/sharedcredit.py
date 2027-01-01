"""Disjoint agreements over the observed calendar. No participant records."""

from itertools import combinations
from fractions import Fraction as F
import sys
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
from catchtiming import classify, median, mean, read
from landingpact import pact


def partitions(s):
    if not s:
        yield ()
        return
    for n in range(len(s)):
        for more in combinations(s[1:], n):
            group = (s[0],) + more
            for rest in partitions(tuple(i for i in s if i not in group)):
                yield (group,) + rest


def capacity(rows, group, d, bilateral=False):
    """All members must both give and receive. Check every assigned role."""
    n = len(rows)
    events = [
        (t, i, j)
        for t, row in enumerate(rows)
        for i in group
        for j in group
        if row[i] == 1 and row[j] == -1
    ]
    if not events:
        return 0
    rules = []
    cap = []

    def indicator(cond):
        return np.array([int(cond(*e)) for e in events])

    for i in group:
        a = indicator(lambda t, u, v: u == i)
        b = indicator(lambda t, u, v: v == i)
        if not a.any() or not b.any():
            return 0
        rules.extend([-a, -b, -d.numerator * (2 * a + b)])
        cap.extend([-1, -1, -n * (d.denominator - d.numerator)])
        for k in range(n):
            rules.append(indicator(lambda t, u, v: t == k and i in (u, v)))
            cap.append(1)
    if bilateral:
        for i, j in combinations(group, 2):
            a = indicator(lambda t, u, v: (u, v) == (i, j))
            b = indicator(lambda t, u, v: (u, v) == (j, i))
            rules.extend([a - n * b, b - n * a])
            cap.extend([0, 0])
    mat = np.array(rules)
    result = milp(
        -np.ones(len(events)),
        integrality=1,
        bounds=Bounds(0, 1),
        constraints=LinearConstraint(mat, -np.inf, cap),
        options={"mip_rel_gap": 0.0},
    )
    if result.status == 2:
        return 0
    assert result.success
    x = np.rint(result.x).astype(int)
    assert np.all((0 <= x) & (x <= 1)) and np.all(mat @ x <= cap)
    chosen = [e for e, on in zip(events, x) if on]
    assert len(chosen) == round(-result.fun)
    assert len({(t, i) for t, u, v in chosen for i in (u, v)}) == 2 * len(chosen)
    for i in group:
        a = sum(u == i for t, u, v in chosen)
        b = sum(v == i for t, u, v in chosen)
        assert min(a, b) > 0 and pact(2, F(a, a + b), F(a + b, n), d)[2][0] >= 2
    if bilateral:
        edges = {(u, v) for t, u, v in chosen}
        assert edges == {(v, u) for u, v in edges}
    return len(chosen)


def frontier(rows, d, bilateral=False):
    sites = tuple(range(len(rows[0])))
    values = {
        g: capacity(rows, g, d, bilateral)
        for k in range(1, len(sites) + 1)
        for g in combinations(sites, k)
    }
    scores = {}
    for plan in partitions(sites):
        if any(len(g) > 1 and not values[g] for g in plan):
            continue
        total = sum(values[g] for g in plan)
        remaining = total - max(values[g] for g in plan)
        size = max(map(len, plan))
        scores[size, total] = max(scores.get((size, total), 0), remaining)
    for k in range(2, len(sites) + 1):
        choices = [(total, left) for (size, total), left in scores.items() if size <= k]
        yield k, max(choices), max((left, total) for total, left in choices)


if __name__ == "__main__":
    data = read(sys.argv[1:])
    print(
        "baseline discount pair-reversal | size cap: best total/survive, best survive/total"
    )
    for fn in (median, mean):
        for d in (F(2, 3), F(27, 37), F(3, 4), F(4, 5), F(9, 10)):
            for reverse in (True, False):
                print(
                    fn.__name__,
                    d,
                    reverse,
                    *[
                        f"{k}: {a}/{b} {c}/{e}"
                        for k, (a, b), (c, e) in frontier(
                            classify(data, fn), d, reverse
                        )
                    ],
                )

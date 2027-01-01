"""Within-domain matching bounds for the public TBCRC049 workbook."""

import contextlib, io
from itertools import combinations, permutations
from fractions import Fraction
from math import prod
from collections import defaultdict

with contextlib.redirect_stdout(io.StringIO()):
    import tbitems as t
b = t.t

blocks = [(0, 5), (5, 27), (27, 33)]


def records(strict):
    panel = defaultdict(dict)
    for c, i in b.refs.items():
        p, k = t.a[c[0] + "2"], t.a["B" + c[1:]]
        d = t.a.get("C" + str(i))
        if strict and (not d or b.dates.get((p, k)) != d):
            continue
        r = b.t.md.get((p, k))
        if not r or "" in r:
            continue
        x = tuple(int(t.a[l + str(i)]) for l in "DEFGH") + tuple(
            -int(z) for z in r[:28]
        )
        assert k not in panel[p]
        panel[p][k] = x
    for v in panel.values():
        if "Cycle 1" in v and len(v) > 1:
            yield [v.pop("Cycle 1")] + list(v.values())


def uniform(x, y, h):
    # Assign better-total scores x to lower-total slots y, hardest slot first.
    p = Fraction(1)
    for j, b in enumerate(sorted(y, reverse=True)):
        choices = sum(a + h >= b for a in x) - j
        if choices <= 0:
            return Fraction(0)
        p *= Fraction(choices, len(x) - j)
    return p


def compare(x, y, h):
    obs = min(t.diff(x, y)) >= -h
    possible = all(
        a + h >= b for l, r in blocks for a, b in zip(sorted(x[l:r]), sorted(y[l:r]))
    )
    chance = prod(uniform(x[l:r], y[l:r], h) for l, r in blocks)
    assert (chance > 0) == possible and (not obs or possible)
    return obs, possible, chance


def pairs(v):
    for x, y in combinations(v, 2):
        sums = t.totals(t.diff(x, y))
        if t.ordered(sums):
            yield (x, y) if min(sums) >= 0 else (y, x)


def aligned(x):
    return tuple(z if i < 5 else z + 10 for i, z in enumerate(x))


def counts(x):
    u = aligned(x)
    assert all(0 <= z <= 10 for z in u)
    return [tuple(sum(z >= j for z in u[l:r]) for j in range(1, 11)) for l, r in blocks]


def steps(x, y):
    d = [t.diff(a, b) for a, b in zip(counts(x), counts(y))]
    assert tuple(map(sum, d)) == t.totals(t.diff(x, y))
    return d


def score(d, R, op):
    return all(sum(op(z, z * R) for z in domain) > 0 for domain in d)


def witness(x, y, R, high):
    def f(z):
        return z + (R - 1) * sum(z >= j for j in high)

    return t.good(t.diff(list(map(f, aligned(x))), list(map(f, aligned(y)))))


# Verify the counting recurrence on small vectors with ties.
for h in (0, 1, 2):
    x = (1, 1, 2, 3, 4)
    y = (0, 1, 2, 3, 4)
    perms = list(permutations(x))
    assert uniform(x, y, h) == Fraction(
        sum(min(t.diff(p, y)) >= -h for p in perms), len(perms)
    )

for strict in (True, False):
    panel = list(records(strict))
    assert [[t.diff(x, v[0]) for x in v[1:]] for v in panel] == list(t.load(strict))
    for name, ps in [
        ("ordered", [p for v in panel for p in pairs(v)]),
        ("gains", [(x, v[0]) for v in panel for x in v[1:] if t.good(t.diff(x, v[0]))]),
    ]:
        for x, y in ps:
            assert compare(x, y, 0)[1] == all(min(d) >= 0 for d in steps(x, y))
        for h in (0, 1, 2, 3, 4):
            obs, possible, chance = map(sum, zip(*(compare(x, y, h) for x, y in ps)))
            print(strict, name, len(ps), h, obs, possible, round(float(chance), 5))
    for R, low, high in [(1, (), ()), (2, (), (9,)), (4, (1, 6, 7, 8), (5, 9))]:

        def bound(op):
            return [any(score(steps(x, v[0]), R, op) for x in v[1:]) for v in panel]

        def check(q):
            return [any(witness(x, v[0], R, q) for x in v[1:]) for v in panel]

        assert bound(min) == check(low) and bound(max) == check(high)
        print("spacing", R, sum(check(low)), sum(check(high)))

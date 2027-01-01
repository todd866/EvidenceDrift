"""Aggregate TBCRC049 analysis. Requires tbdates.py and tbstate.py."""

import contextlib, io
from collections import defaultdict, Counter
from itertools import combinations

with contextlib.redirect_stdout(io.StringIO()):
    import tbdates as t
a = t.a


def totals(x):
    return (sum(x[:5]), sum(x[5:27]), sum(x[27:]))


def diff(x, y):
    return tuple(u - v for u, v in zip(x, y))


def load(strict):
    panel = defaultdict(dict)
    for c, i in t.refs.items():
        p, k = a[c[0] + "2"], a["B" + c[1:]]
        d = a.get("C" + str(i))
        if strict and (not d or t.dates.get((p, k)) != d):
            continue
        r = t.t.md.get((p, k))
        if not r or "" in r:
            continue
        x = tuple(int(a[l + str(i)]) for l in "DEFGH") + tuple(-int(z) for z in r[:28])
        assert totals(x) == (int(a[c]), -int(r[-2]), -int(r[-1]))
        assert k not in panel[p] and len(x) == 33 and all(0 <= z <= 10 for z in x[:5])
        panel[p][k] = x
    for v in panel.values():
        if "Cycle 1" in v and len(v) > 1:
            base = v.pop("Cycle 1")
            yield [diff(x, base) for x in v.values()]


# Zero-based indices in LASA D:H, MDASI E:Z and MDASI AC:AH order.
# Post hoc witnesses found by mixed integer optimisation. No solver needed
# for either side of the sharp bound.
witnesses = {
    1: {},
    2: {2: 2, 29: 2, 30: 2, 31: 2},
    4: {2: 2, 7: 2, 12: 4, 13: 3, 17: 4, 18: 2, 25: 4, 31: 4},
}


def ordered(x):
    return min(x) >= 0 and max(x) > 0 or max(x) <= 0 and min(x) < 0


def good(x):
    return min(totals(x)) > 0


for strict in (True, False):
    vs = list(load(strict))
    assert len(vs) == 10
    pairs = [diff(x, y) for v in vs for x, y in combinations(v + [(0,) * 33], 2)]
    assert all(not ordered(x) or ordered(totals(x)) for x in pairs)
    print(
        "same date required",
        strict,
        "pairs, ordered by totals, ordered by items",
        len(pairs),
        sum(ordered(totals(x)) for x in pairs),
        sum(ordered(x) for x in pairs),
    )
    allrows = [x for v in vs for x in v]
    gains = [x for x in allrows if good(x)]
    assert len(gains) == (19 if strict else 20)
    print(
        "gains, declines >=2, >=3, >=5",
        len(gains),
        *[sum(min(x) <= -h for x in gains) for h in (2, 3, 5)]
    )
    print(
        "any decline within each domain",
        [sum(min(x[l:h]) < 0 for x in gains) for l, h in [(0, 5), (5, 27), (27, 33)]],
    )
    lasa = [x for x in allrows if sum(x[:5]) > 0]
    print(
        "LASA gains, physical, intellectual, either lower",
        len(lasa),
        sum(x[0] < 0 for x in lasa),
        sum(x[3] < 0 for x in lasa),
        sum(min(x[0], x[3]) < 0 for x in lasa),
    )
    for R, w in witnesses.items():
        assert all(0 <= i < 33 and 1 <= s <= R for i, s in w.items())

        def guaranteed(x):
            return good([min(z, R * z) for z in x])

        def shared(x):
            return good([w.get(i, 1) * z for i, z in enumerate(x)])

        assert all(not guaranteed(x) or shared(x) for x in allrows)
        lower = [any(map(guaranteed, v)) for v in vs]
        actual = [any(map(shared, v)) for v in vs]
        assert lower == actual and sum(lower) == {1: 4, 2: 3, 4: 1}[R]
        print(
            "R, sharp minimum people, guaranteed visits, witness visits, new visits",
            R,
            sum(lower),
            sum(map(guaranteed, allrows)),
            sum(map(shared, allrows)),
            sum(shared(x) and not good(x) for x in allrows),
        )

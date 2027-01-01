"""Noncommercial research. Jorgensen 1980 via D-PLACE WNAI v3.2, CC BY-NC 4.0."""

from collections import defaultdict, Counter
from itertools import product
from math import asin, cos, radians, sin, sqrt
from feuds import read


def sample():
    rows = defaultdict(dict)
    keys = {135, 146, 260, 271, 279, 281, 284, 318}
    for r in read(
        "data", "701282700c3d57131c6c01a0f3112c7fb76e05b77596d801614ec5b6ac773316"
    ):
        k = int(r["Var_ID"][4:])
        if k not in keys:
            continue
        d = rows[r["Soc_ID"]]
        assert k not in d
        v = r["Code_ID"].split("-")[-1]
        d[k] = None if v == "NA" else int(v)
    assert len(rows) == 172 and all(set(r) == keys for r in rows.values())
    for s in read(
        "societies", "d505868abdd837d171aae8e5f454dc2cb4d49b07a654e851fcda317c92a90641"
    ):
        r = rows[s["ID"]]
        r["xy"] = tuple(map(float, (s["Latitude"], s["Longitude"])))
        r["lang"] = s["Glottocode"]
    return list(rows.values())


def distance(a, b):
    x, y = map(radians, a["xy"])
    u, v = map(radians, b["xy"])
    return 12742 * asin(
        sqrt(sin((x - u) / 2) ** 2 + cos(x) * cos(u) * sin((y - v) / 2) ** 2)
    )


def pairs(left, right, km, keys):
    return [
        (i, j, int(a[260] == 1) - int(b[260] == 1))
        for (i, a), (j, b) in product(enumerate(left), enumerate(right))
        if distance(a, b) <= km and all(a[k] == b[k] for k in keys)
    ]


def summary(ps):
    return (
        len(ps),
        len({i for i, j, z in ps}),
        len({j for i, j, z in ps}),
        *(sum(z == s for i, j, z in ps) for s in (1, 0, -1)),
    )


def disjoint(ps):
    """Keep extrema of the gap for each reachable set of right endpoints."""
    by_left = defaultdict(list)
    for i, j, z in ps:
        by_left[i].append((j, z))
    states = {0: (0, 0)}
    for options in by_left.values():
        nxt = states.copy()
        for mask, (lo, hi) in states.items():
            for j, z in options:
                bit = 1 << j
                if mask & bit:
                    continue
                target = mask | bit
                a, b = nxt.get(target, (lo + z, hi + z))
                nxt[target] = (min(a, lo + z), max(b, hi + z))
        states = nxt
    n = max(m.bit_count() for m in states)
    scores = [v for m, v in states.items() if m.bit_count() == n]
    return n, min(a for a, b in scores), max(b for a, b in scores)


def main():
    rows = sample()
    top = [r for r in rows if r[135] == 7]
    assert len(top) == 66 and all(r[146] == 3 and r[260] and r[279] for r in top)
    print(
        "Fishing succession, house succession, records, outside access denied, ranked, seasonal departures (284=4)"
    )
    for f, h in sorted(set((r[279], r[281] or 0) for r in top)):
        g = [r for r in top if (r[279], r[281] or 0) == (f, h)]
        print(
            f,
            h or "NA",
            len(g),
            sum(r[260] == 1 for r in g),
            sum(r[318] == 3 for r in g),
            sum(r[284] == 4 for r in g),
        )
    left, right = ([r for r in top if r[279] == 5 and r[281] == k] for k in (2, 4))
    assert all(r[271] and r[318] and r["lang"] for r in left + right)
    print("House, ownership, rank, denial, count")
    for key, n in sorted(
        Counter(
            (r[281], r[271], r[318], int(r[260] == 1)) for r in left + right
        ).items()
    ):
        print(*key, n)
    print(
        "Distinct language codes left, right, union",
        *(len({r["lang"] for r in g}) for g in (left, right, left + right)),
    )
    print(
        "km, controls, pairs, left used, right used, left alone denies, same, right alone denies, max disjoint, min/max excess denials"
    )
    for km in (25, 50, 100, 200, 500, 20000):
        for keys in [(), (271,), (271, 318)]:
            ps = pairs(left, right, km, keys)
            print(km, keys, *summary(ps), *disjoint(ps))
    print(
        "Other production codes including unknown, same two pairs",
        sorted(
            Counter(
                (r[281], r[260])
                for r in rows
                if r[135] != 7 and r[279] == 5 and r[281] in (2, 4)
            ).items()
        ),
    )


if __name__ == "__main__":
    main()

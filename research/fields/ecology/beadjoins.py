"""Overlap and recurrence of coarse proxies for shell attachment."""

import sys
from collections import Counter, defaultdict
from functools import cache
from itertools import combinations
from math import dist, factorial, prod

import mnasra


def flags(cols, smooth=True):
    # lip, parietal wall, spiral whorl, ventral, ventral bulge, dorsal
    a = smooth and {0, 1} <= cols
    b = {3, 5} <= cols
    return (int(a), int(b), int(a and b), int(a and 5 in cols))


def add(a, b):
    return tuple(i + j for i, j in zip(a, b, strict=True))


ZERO = (0, 0, 0, 0)


def triples(cols):
    return tuple(int(cols == set(t)) for t in combinations((0, 1, 3, 5), 3))


def margins(degrees, totals, statistic=flags):
    # Collapse the labelled one-facet rows into a multinomial count.
    singles = sum(d == 1 for d in degrees)
    multi = sorted((d for d in degrees if d > 1), reverse=True)
    assert sum(degrees) == sum(totals)

    @cache
    def visit(i, left):
        if i == len(multi):
            return {ZERO: factorial(singles) // prod(factorial(n) for n in left)}
        out = Counter()
        for subset in combinations([j for j, n in enumerate(left) if n], multi[i]):
            rest = tuple(n - int(j in subset) for j, n in enumerate(left))
            inc = statistic(set(subset))
            for key, ways in visit(i + 1, rest).items():
                out[add(key, inc)] += ways
        return out

    return visit(0, tuple(totals))


def locations(r, cut=1):
    return {i for i, v in enumerate(r[24:30]) if (v or 0) >= cut}


def tally(rows, need=False, cut=1):
    total = ZERO
    for r in rows:
        total = add(total, flags(locations(r, cut), not need or bool(r[22])))
    return total


def shuffle(rows, keys, statistic=flags):
    groups = defaultdict(list)
    for r in rows:
        groups[tuple(bool(r[i]) if i == 22 else r[i] for i in keys)].append(
            locations(r)
        )
    distn = {ZERO: 1}
    for group in groups.values():
        sub = margins(
            [len(s) for s in group],
            [sum(j in s for s in group) for j in range(6)],
            statistic,
        )
        nxt = Counter()
        for a, x in distn.items():
            for b, y in sub.items():
                nxt[add(a, b)] += x * y
        distn = nxt
    return distn


def report(rows):
    worn = [r for r in rows if r[23] == "Y"]
    main = [r for r in worn if r[21] in ("d", "g", "h")]
    print("group n A B both AplusDorsal")
    for label, subset in [
        ("worn", worn),
        ("flat", [r for r in worn if r[21].startswith("j")]),
        ("dgh", main),
        ("dg", [r for r in main if r[21] != "h"]),
    ]:
        print(label, len(subset), *tally(subset))
    print("A also needs smoothing", *tally(main, True))
    print("facet scores at least two", *tally(main, cut=2))
    print("dgh degree counts", sorted(Counter(len(locations(r)) for r in main).items()))
    print("dgh site totals", *[sum(j in locations(r) for r in main) for j in range(6)])
    assert all(locations(r) <= {0, 1, 3, 5} for r in main)
    print(
        "triples",
        sorted(
            Counter(
                tuple(sorted(locations(r))) for r in main if len(locations(r)) == 3
            ).items()
        ),
    )
    obs = tally(main)
    for keys in [(), (21,), (22,), (16,), (21, 22), (2,)]:
        data = [r for r in main if 2 not in keys or all(r[3:6])]
        assert tally(data) == obs
        distribution = shuffle(data, keys)
        patterns = shuffle(data, keys, triples)
        assert sum(patterns.values()) == sum(distribution.values())
        print(
            "n and chance any triple at least three",
            len(data),
            f"{sum(v for k, v in patterns.items() if max(k) >= 3) / sum(patterns.values()):.5f}",
        )
        n = sum(distribution.values())
        assert distribution[obs] > 0
        print("strata", keys, "tables", n)
        for j in (0, 1, 3):
            exp = sum(x[j] * count for x, count in distribution.items()) / n
            tail = sum(count for x, count in distribution.items() if x[j] >= obs[j]) / n
            print(j, f"{exp:.3f} {tail:.5f}")
    for j in (0, 1):
        for need in [False, True] if j == 0 else [False]:
            subset = [
                r for r in main if flags(locations(r), not need or bool(r[22]))[j]
            ]
            assert all(all(r[3:6]) for r in subset)
            spans = [dist(x[3:6], y[3:6]) for x, y in combinations(subset, 2)]
            print(
                "proxy",
                j,
                "smooth",
                need,
                len(subset),
                "squares",
                len({r[2] for r in subset}),
                sorted(Counter(r[7] for r in subset).items()),
                "min max m",
                f"{min(spans):.3f} {max(spans):.3f}",
            )


if __name__ == "__main__":
    report(mnasra.read(sys.argv[1]))

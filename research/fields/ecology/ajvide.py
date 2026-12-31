"""Reallocate abstract burial roles. No genomes or isotope records required."""

from collections import Counter
from itertools import combinations, permutations
from math import comb

GROUPS = ((0, 3), (1, 4, 5), (6, 7), (2, 8), (9,))
SEX = "MFFFMFMFFM"
FIRST = {(0, 3), (4, 5)}
SECOND = FIRST | {(1, 4), (1, 5)}
WITHIN = SECOND | {(6, 7), (2, 8)}
KIN = WITHIN | {(7, 9)}
MATERNAL = {(4, 5), (4, 6), (5, 6), (7, 8)}


def pair(i, j):
    return min(i, j), max(i, j)


def edges(p):
    return frozenset(pair(p[i], p[j]) for g in GROUPS for i, j in combinations(g, 2))


def allocations(sex=False, infant=False, siblings=False):
    for a in permutations(range(3)):
        for b in permutations(range(3, 10)):
            p = a + b
            if p[4] > p[5] or p[6] > p[7]:
                continue
            if infant and p[9] != 9:
                continue
            if siblings and p[4:6] != (4, 5):
                continue
            if sex and any(
                sorted(SEX[p[i]] for i in g) != sorted(SEX[i] for i in g)
                for g in GROUPS
            ):
                continue
            yield edges(p)


def report():
    print(
        "sex infant siblings | arrangements distinct | at least observed links (first, first+second, through third incl extra, maternal) | maximum arrangements with all six after adding 0 1 2 fixed edges"
    )
    for s, i, b in [
        (False, False, False),
        (True, False, False),
        (True, True, False),
        (True, True, True),
    ]:
        choices = Counter(allocations(s, i, b))
        scores = [
            sum(n for e, n in choices.items() if len(e & k) >= len(WITHIN & k))
            for k in (FIRST, SECOND, KIN, MATERNAL)
        ]
        holes = Counter()
        for e, n in choices.items():
            missing = e - KIN
            if len(missing) <= 2:
                for size in range(len(missing), 3):
                    for extra in combinations(
                        set(combinations(range(10), 2)) - KIN - missing,
                        size - len(missing),
                    ):
                        holes[missing.union(extra)] += n
        best = [max(v for k, v in holes.items() if len(k) == r) for r in range(3)]
        print(
            int(s), int(i), int(b), sum(choices.values()), len(choices), *scores, *best
        )
    print("family cluster child pair choices, all six links")
    local = [WITHIN - {(6, 7)} | {q} for q in combinations((6, 7, 9), 2)]
    print(len(local), sum(e <= KIN for e in local))
    print("within-grave pairs, first, up to second, up to third, same maternal label")
    for g in GROUPS[:-1]:
        e = set(combinations(g, 2))
        print(len(e), *(len(e & k) for k in [FIRST, SECOND, KIN, MATERNAL]))


# Krooks and Boethius table 1 and figure 5. Valid laser spots per tooth.
# Baltic pike, other pike, cyprinids. The excluded pike had no valid spots.
FISH = [([7], [3], [6, 5, 1, 8]), ([5], [1], [7, 1]), ([6], [], [1, 6, 2, 2, 3, 3])]


def fish():
    print(
        "minimum spots | Baltic pike, other pike, cyprinids, contexts with both signatures | Baltic fraction pike, all"
    )
    for m in range(1, 9):
        counts = [[sum(x >= m for x in group) for group in area] for area in FISH]
        a, b, c = map(sum, zip(*counts, strict=True))
        both = sum(x > 0 and y + z > 0 for x, y, z in counts)
        print(
            m,
            a,
            b,
            c,
            both,
            f"{a / (a + b):.3f}" if a + b else "-",
            f"{a / (a + b + c):.3f}",
        )
    print(
        "valid spots by category", *[sum(map(sum, g)) for g in zip(*FISH, strict=True)]
    )


def fisher(s):
    # Condition on 7 multiple graves and s+6 graves containing children.
    ways = [comb(7, i) * comb(69, s + 6 - i) for i in range(8)]
    lo, hi = 0, 1000
    for _ in range(75):
        mid = (lo + hi) / 2
        if sum((i - 6) * x * mid**i for i, x in enumerate(ways)) > 0:
            hi = mid
        else:
            lo = mid
    return mid, sum(x for x in ways if x <= ways[6]) / sum(ways)


def occupancy(sizes, children, singles=69):
    # coefficient of the generating polynomial by (children, occupied graves)
    states = Counter({(0, 0): 1})
    for n in sizes:
        temp = Counter()
        for (used, hit), count in states.items():
            for j in range(n + 1):
                temp[used + j, hit + (j > 0)] += count * comb(n, j)
        states = temp
    dist = Counter()
    for (used, hit), count in states.items():
        if used <= children:
            dist[hit] += count * comb(singles, children - used)
    assert sum(dist.values()) == comb(singles + sum(sizes), children)
    return dist


def ages():
    print("implied single graves with child, conditional odds ratio, two-sided Fisher")
    for s in range(1, 69):
        odds, p = fisher(s)
        if round(odds, 3) == 18.964:
            print(s, f"{odds:.6f}", f"{p:.6f}")
    print(
        "extra triple graves, total children, mean occupied multiple graves, P(at least six), P(at least six and >= observed children in multiple graves)"
    )
    for t in range(4):
        sizes = [2, 2, 2, 3] + [3] * t + [2] * (3 - t)
        for k in range(8, 11 + min(t, 2)):
            d = occupancy(sizes, 16 + k)
            n = sum(d.values())
            joint = sum(
                sum(v for i, v in occupancy(sizes, j, 0).items() if i >= 6)
                * comb(69, 16 + k - j)
                for j in range(k, sum(sizes) + 1)
            )
            print(
                t,
                16 + k,
                *(
                    f"{x:.5f}"
                    for x in [
                        sum(i * v for i, v in d.items()) / n,
                        sum(v for i, v in d.items() if i >= 6) / n,
                        joint / n,
                    ]
                ),
            )


if __name__ == "__main__":
    ages()
    report()
    fish()

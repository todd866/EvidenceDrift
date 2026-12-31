"""Lamalera 1999. Published aggregate counts only, no individual records."""

from math import comb

# Table 2 column totals and starred counts in boat order.
CLUSTER = (7, 12, 8, 11, 11, 8, 10, 9, 13, 7, 11, 8, 8, 6, 10, 10, 9, 9, 10, 12)
CORE = (2, 3, 5, 9, 6, 3, 8, 5, 4, 4, 8, 3, 2, 5, 6, 6, 3, 7, 3, 4)


def pools(thirteen):
    # Tables 1/2 differ for boat 13. One lineage operates boats 1,10,19.
    singles = (5, 7, 9, 9, 5, 13, 5, 5, 8, 7, thirteen, 9, 15, 10, 5, 12, 4)
    return [(10, 3)] + [(s, 1) for s in singles]


def frontline(thirteen, size=8):
    # Minimum outside seats to run exactly k simultaneous boats.
    costs = [0]
    for n, boats in pools(thirteen):
        choices = [max(0, size * j - n) for j in range(boats + 1)]
        costs = [
            min(
                costs[k - j] + choices[j]
                for j in range(boats + 1)
                if 0 <= k - j < len(costs)
            )
            for k in range(len(costs) + boats)
        ]
    return costs


def mix():
    # Probability of unlike lineages for a pair within a cluster.
    # Unstarred pair counts include a triple in cluster 20.
    extra = (2, 1, 0, 0, 1, 0, 0, 1, 1, 0, 0, 0, 1, 0, 1, 0, 1, 0, 2, 3)
    pairs = sum(comb(n, 2) for n in CLUSTER)
    same = sum(comb(n, 2) for n in CORE) + sum(extra)
    return pairs, same, pairs - same


def report():
    margins = (
        1,
        1,
        9,
        5,
        2,
        1,
        2,
        1,
        1,
        3,
        3,
        4,
        9,
        2,
        5,
        5,
        1,
        2,
        1,
        4,
        10,
        2,
        8,
        2,
        8,
        2,
        2,
        10,
        15,
        12,
        3,
        13,
        5,
        5,
        3,
        4,
        7,
        7,
        9,
    )
    whole = sum(comb(i, 2) for i in margins)
    assert sum(margins) == sum(CLUSTER)
    print(
        "sample pairs, same, random expected within clusters",
        comb(sum(margins), 2),
        whole,
        round(mix()[0] * whole / comb(sum(margins), 2), 2),
    )
    print("sample, core, outside, strict majority, tie at half")
    print(
        sum(CLUSTER),
        sum(CORE),
        sum(CLUSTER) - sum(CORE),
        sum(2 * n > m for n, m in zip(CORE, CLUSTER)),
        sum(2 * n == m for n, m in zip(CORE, CLUSTER)),
    )
    print("within cluster pairs, same, different", *mix())
    print("boats from core, from whole clusters, fully pooled")
    print(
        *(sum(i >= 8 for i in v) for v in [CORE, CLUSTER]), min(20, sum(CLUSTER) // 8)
    )
    for n in (2, 4):
        print(
            "boat 13 pool, total operating membership", n, sum(i for i, _ in pools(n))
        )
        print("minimum outside seats for 0..20 boats of eight", *frontline(n))
        print("size, minimum outside seats at full launch, extra people beyond 189")
        for size in range(8, 15):
            print(size, frontline(n, size)[20], max(0, 20 * size - 189))


if __name__ == "__main__":
    report()

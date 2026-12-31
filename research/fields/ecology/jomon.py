"""Odake Table 1, DOI 10.1537/ase.2202192. Counts of rows, not unique IDs."""

from fractions import Fraction as F
from math import comb
from collections import Counter

# subgroup, phase, Juvenile (J) or Adult/Mature/Old (A),
# Male, Male?, Female, Female?, definite stones, examples, overlap
cells = [
    (1, 1, "A", 1, 0, 0, 0, 1, 0, 0),
    (1, 2, "A", 2, 1, 2, 2, 1, 0, 0),
    (1, 2, "J", 3, 0, 0, 0, 1, 2, 1),
    (1, 3, "A", 7, 0, 2, 1, 1, 0, 0),
    (1, 3, "J", 2, 0, 0, 0, 1, 0, 0),
    (1, 4, "A", 2, 0, 1, 0, 0, 0, 0),
    (1, 4, "J", 1, 0, 1, 0, 0, 0, 0),
    (3, 1, "A", 2, 0, 0, 0, 0, 0, 0),
    (3, 3, "A", 5, 1, 0, 0, 1, 2, 1),
    (3, 3, "J", 0, 0, 0, 1, 0, 0, 0),
    (3, 4, "A", 4, 1, 1, 0, 0, 0, 0),
    (3, 4, "J", 2, 0, 1, 0, 1, 0, 0),
    (4, 1, "A", 1, 0, 1, 1, 0, 0, 0),
    (4, 1, "J", 1, 0, 0, 0, 0, 1, 0),
    (7, 3, "A", 3, 0, 1, 0, 1, 0, 0),
]


def overlap(columns=(), drop64=False, drop45=False):
    totals = Counter()
    for g, p, a, m, q, _, _, s, k, x in cells:
        # Keep all comparison rows. Change only which examples are highlighted.
        if (g, p, a) == (1, 2, "J") and drop64:
            k -= 1
            x -= 1
        if (g, p, a) == (4, 1, "J") and drop45:
            k -= 1
        key = tuple((g, p, a)[i] for i in columns)
        for label, count in zip("nskx", [m + q, s, k, x]):
            totals[key, label] += count
    dist = Counter({0: F(1)})
    for key in sorted({i for i, _ in totals}):
        n, s, k = [totals[key, label] for label in "nsk"]
        if not k:
            continue
        new = Counter()
        for i in range(max(0, k - n + s), min(k, s) + 1):
            prob = F(comb(s, i) * comb(n - s, k - i), comb(n, k))
            for j, v in dist.items():
                new[j + i] += v * prob
        dist = new
    seen = sum(v for (_, label), v in totals.items() if label == "x")
    assert sum(dist.values()) == 1
    return (
        seen,
        sum(i * v for i, v in dist.items()),
        sum(v for i, v in dist.items() if i >= seen),
    )


if __name__ == "__main__":
    m, q, f, u, s, k, x = [sum(c[i] for c in cells) for i in range(3, 10)]
    print("M M? F F? stones examples both", m, q, f, u, s, k, x)
    print("all five male incl tentative", F(comb(m + q, k), comb(m + q + f + u, k)))
    print("examples | match | observed expected P(at least observed)")
    for name, d, e in [
        ("five", False, False),
        ("four", True, False),
        ("three", True, True),
    ]:
        for cols in [(), (2,), (0, 1, 2)]:
            print(name, cols, *overlap(cols, d, e))

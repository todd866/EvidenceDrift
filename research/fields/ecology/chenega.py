"""Sharp intersections of published counts. No household records."""

from fractions import Fraction
from itertools import product

# Stratton and Chisum, TP139 tables 2 and 6.
# n, harvested other clams, used other clams, used king crab, used shrimp,
# harvested king crab, harvested shrimp
OLD = 14, 14, 12, 3, 4, 1, 1
NEW = 15, 14, 14, 14, 15, 1, 4


def overlap(n, counts):
    if not counts or any(c < 0 or c > n for c in counts):
        raise ValueError
    return max(0, sum(counts) - (len(counts) - 1) * n), min(counts)


def profiles(data):
    n, c, u, k, s, h, t = data
    both = [k, s, n - h, n - t]
    return [
        overlap(n, row)
        for row in [both, [c, *both], [c, u, *both], [c, k, s], [c, n - h, n - t]]
    ]


def coverage(total_old, total_new, a, b):
    # All missing old fit, no missing new fit.
    return Fraction(a + total_old - OLD[0], total_old), Fraction(b, total_new)


def main():
    for data in (OLD, NEW):
        print(
            "n",
            data[0],
            "both, add clam harvest, also clam use, ignore crustacean harvest, ignore crustacean use",
            profiles(data),
        )
    print("new core plus receipt both", overlap(15, [14, 14, 15, 14, 11, 13, 10]))
    print(
        "new used without harvest or receipt, king and shrimp",
        overlap(15, [14, 14, 2]),
        overlap(15, [15, 11, 5]),
    )
    for j in (1, 2):
        a, b = profiles(OLD)[j][1], profiles(NEW)[j][0]
        print("profile", j, "minimum observed gap", Fraction(b, 15) - Fraction(a, 14))
        for total in range(19, 26):
            old, new = coverage(total, 17, a, b)
            print("old frame", total, old, new, "min difference", new - old)
        print(
            "minimum changed household profiles to erase observed ordering",
            min(
                i + k
                for i, k in product(range(15 - a), range(b + 1))
                if (a + i) * 15 >= (b - k) * 14
            ),
        )
    for label, lo, hi, x, y in [
        ("former resident", 187, 487, 182, 287),
        ("commercial fishing", 249, 569, 240, 265),
    ]:
        print(
            label,
            "harvest/use gaps",
            hi - lo,
            y - x,
            "fraction retained",
            Fraction(y - x, hi - lo),
            "rounding interval",
            Fraction(y - x - 1, hi - lo + 1),
            Fraction(y - x + 1, hi - lo - 1),
        )
    for label, h, u in [
        ("king", 414, 2484),
        ("shrimp", 555, 4852),
        ("both", 969, 7336),
        ("halibut", 23350, 14590),
        ("all three", 24319, 21926),
    ]:
        print(
            label,
            "harvest minus use lb",
            (h - u) / 10,
            "max fraction same-year harvest could cover",
            min(Fraction(1), Fraction(h, u)),
        )


if __name__ == "__main__":
    main()

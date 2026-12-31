"""One opportunity. Exact finite probabilities under two travel assumptions."""

from fractions import Fraction as Q
from math import comb


def binomial(n, k, p):
    return comb(n, k) * p**k * (1 - p) ** (n - k)


def trial(big, small, loss, common):
    # All departures leave the source. A common loss is an all-or-none event.
    depart = Q(1, 10)
    safe = region = expected = Q(0)
    for k in range(big + 1):
        pk = binomial(big, k, depart)
        distal = (
            [(0, loss), (k, 1 - loss)]
            if common
            else [(a, binomial(k, a, 1 - loss)) for a in range(k + 1)]
        )
        for a, p in distal:
            prob = pk * p
            safe += prob * (min(big - k, small + a) >= 13)
            region += prob * (big - k + small + a < 25)
            expected += prob * (k - a)
    assert expected == big * depart * loss
    return safe, region, expected


def main():
    for big, small in [(60, 10), (30, 10), (20, 6), (26, 0)]:
        for common in [False, True]:
            for loss in [Q(1, 20), Q(1, 10)]:
                result = trial(big, small, loss, common)
                print(
                    big,
                    small,
                    "shared" if common else "individual",
                    float(loss),
                    "both >=13, total <25, mean lost",
                    *[round(float(x), 8) for x in result],
                )


if __name__ == "__main__":
    main()

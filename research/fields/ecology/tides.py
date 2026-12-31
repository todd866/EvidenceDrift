"""Synthetic plant maps. All rates are gross kcal per hour."""

from fractions import Fraction as F

MEAN, SD, TOP = 141, 221, 2079
SECOND = SD**2 + MEAN**2
SEA, HOURS = 1492, 180


def map_law(m):
    # Match first and second moments on {0, m, TOP}.
    if not 0 < m < TOP:
        raise ValueError(m)
    mid = F(TOP * MEAN - SECOND, m * (TOP - m))
    high = F(SECOND - m * MEAN, TOP * (TOP - m))
    p = (1 - mid - high, mid, high)
    if min(p) < 0:
        raise ValueError(m)
    return list(zip((0, m, TOP), p))


def best(law, k):
    if k < 1:
        raise ValueError(k)
    total = cdf = F(0)
    for x, p in law:
        total += x * ((cdf + p) ** k - cdf**k)
        cdf += p
    return total


def threshold(rate, h):
    return F(h * (SEA - MEAN), HOURS * (rate - MEAN))


def report():
    print("shore hours, gross gain, equivalent plant rate")
    for h in (20, 25, 30):
        print(h, h * (SEA - MEAN), f"{MEAN + h * (SEA - MEAN) / HOURS:.2f}")
    print(
        "middle, % at each support point, choices, expected best, required usable share (%) for 20/25/30 shore hours"
    )
    for m in (141, 300, 480):
        law = map_law(m)
        for k in (2, 4, 8):
            rate = best(law, k)
            print(
                m,
                *(f"{float(100 * p):.3f}" for _, p in law),
                k,
                f"{float(rate):.2f}",
                *(f"{float(100 * threshold(rate, h)):.1f}" for h in (20, 25, 30)),
            )


if __name__ == "__main__":
    report()

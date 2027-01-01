"""Aggregate reconstruction from Benjamin et al. (2026), sections 2.4, 3.5, 4.2."""

from fractions import Fraction
from itertools import product
from math import comb, prod


# Granophyre, andesite/basalt/dolerite field, volcaniclastic sedimentary.
def infer(n, percent):
    (x,) = [i for i in range(n + 1) if abs(100 * i - n * percent) * 2 < n]
    return x


WH1 = (6, 1, 1)
WH2 = (infer(9, 56), 0, infer(9, 44))
MRH = (infer(12, 25), infer(12, 75), 0)


def add(a, b):
    return tuple(i + j for i, j in zip(a, b, strict=True))


def allocations(a, b):
    """Condition on site totals and numbers of pieces of each rock type."""
    totals = add(a, b)
    den = comb(sum(totals), sum(a))
    for x in product(*(range(v + 1) for v in totals)):
        if sum(x) == sum(a):
            yield x, Fraction(prod(comb(t, i) for t, i in zip(totals, x)), den)


def exact(a, b):
    dist = dict(allocations(a, b))
    assert sum(dist.values()) == 1
    return sum(v for v in dist.values() if v <= dist[a])


def all_at_springs(a, b):
    assert b[-1] == 0
    return Fraction(comb(sum(a), a[-1]), comb(sum(a) + sum(b), a[-1]))


def no_hits(n):
    return 1 - 0.05 ** (1 / n)


def missing(a, b):
    # Add only ABD at springs and G at outcrop, the most favourable additions.
    for total in range(a[0] * b[1] + 1):
        for x in range(total + 1):
            y = total - x
            if (a[1] + x) * (b[0] + y) >= a[0] * b[1]:
                return x, y


def main():
    print(
        "G ABD V | composition two-sided, V confined to springs one-sided, composition after excluding V"
    )
    print("outcrop", MRH)
    for name, a in [("WH1", WH1), ("WH2", WH2), ("pooled", add(WH1, WH2))]:
        print(
            name,
            a,
            *(
                f"{v:.6f}"
                for v in [
                    float(exact(a, MRH)),
                    float(all_at_springs(a, MRH)),
                    float(exact(a[:2], MRH[:2])),
                ]
            ),
        )
    a = add(WH1, WH2)
    print("pooled G vs ABD odds ratio, additions for reversal (spring ABD, outcrop G)")
    print(Fraction(a[0] * MRH[1], a[1] * MRH[0]), missing(a, MRH))
    print("WH1 vs WH2 composition", float(exact(WH1, WH2)))
    print("collapse four WH2 V pieces to k units, keep others separate")
    for k in range(1, 5):
        a = add(WH1, (WH2[0], 0, k))
        print(k, a, round(float(all_at_springs(a, MRH)), 6))
    print("zero V upper rate under independent draws")
    for n in (3, 6, 12):
        print(n, round(no_hits(n), 6))
    print("confirmed pieces per team bottom-hour, WH2 low-high, MRH")
    print(
        *(
            round(x, 4)
            for x in (9 * 60 / (8 * 45), 9 * 60 / (8 * 40), 12 * 60 / (14 * 40))
        )
    )


if __name__ == "__main__":
    main()

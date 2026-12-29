"""Enumerate positive 2x2x2 tables preserving every two-way margin."""

from fractions import Fraction
from itertools import product


def check(cells):
    if len(cells) != 8 or any(type(x) is not int or x <= 0 for x in cells):
        raise ValueError("eight strictly positive integer counts required")


def margins(cells):
    """Order is statin, metformin, outcome, with presence first each time."""
    check(cells)
    return tuple(
        sum(v for i, v in enumerate(cells) if i & mask == target)
        for mask in (3, 5, 6)
        for target in range(8)
        if target & mask == target
    )


def summaries(cells):
    check(cells)
    a, b, c, d, e, f, g, h = cells
    p, q = sum(cells[:4]), sum(cells[4:])
    return (
        Fraction((a + e) * (d + h), (b + f) * (c + g)),
        Fraction(a * d * q + e * h * p, b * c * q + f * g * p),
        Fraction(a * d, b * c),
        Fraction(e * h, f * g),
    )


def compatible(cells, *, same_adjusted=True):
    """One free cell fixes all others by alternating signs along cube edges."""
    check(cells)
    signs = tuple((-1) ** sum(bits) for bits in product((0, 1), repeat=3))
    lower = 1 - min(v for v, s in zip(cells, signs) if s == 1)
    upper = min(v for v, s in zip(cells, signs) if s == -1) - 1
    adjusted = summaries(cells)[1]
    for change in range(lower, upper + 1):
        other = tuple(v + change * s for v, s in zip(cells, signs))
        if not same_adjusted or summaries(other)[1] == adjusted:
            yield other


EXAMPLE = (17, 34, 4, 21, 9, 16, 34, 17)

if __name__ == "__main__":
    for table in compatible(EXAMPLE):
        print(table, *summaries(table))

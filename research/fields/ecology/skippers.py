"""Exact checks of printed summaries, using synthetic frequency tables only."""

from fractions import Fraction
from math import sqrt

N = 17


def rounded(value, printed, scale=100):
    """Nearest unit in the last place. Inputs are exact fractions."""
    return 2 * printed - 1 <= 2 * scale * value < 2 * printed + 1


def rounded_root(squared, printed, scale=100):
    return (2 * printed - 1) ** 2 <= (2 * scale) ** 2 * squared < (2 * printed + 1) ** 2


def moments(mean, sd):
    sums = [s for s in range(N * (mean // 100 + 2)) if rounded(Fraction(s, N), mean)]
    return [
        (s, q)
        for s in sums
        for q in range(s % 2, s * s + 1, 2)
        if rounded_root(Fraction(N * q - s * s, N * (N - 1)), sd)
    ]


def t2(s, q):
    return Fraction((N - 1) * s * s, N * q - s * s)


# Multiplicity, x and y. Constructed counterexamples, no observed pairs.
EXAMPLES = [
    [
        (5, 0, 0),
        (2, 1, 1),
        (2, 2, 2),
        (1, 4, 4),
        (2, 5, 0),
        (2, 6, 0),
        (1, 7, 1),
        (1, 7, 2),
        (1, 7, 7),
    ],
    [
        (5, 1, 0),
        (3, 2, 0),
        (2, 2, 1),
        (3, 3, 2),
        (1, 5, 1),
        (1, 5, 4),
        (1, 7, 7),
        (1, 12, 0),
    ],
    [
        (6, 0, 1),
        (2, 2, 0),
        (1, 3, 0),
        (2, 4, 0),
        (1, 5, 0),
        (1, 5, 1),
        (1, 7, 1),
        (2, 7, 2),
        (1, 7, 8),
    ],
]


def certificate(rows):
    assert all(isinstance(z, int) and z >= 0 for row in rows for z in row)

    def total(f):
        return sum(n * f(x, y) for n, x, y in rows)

    assert total(lambda x, y: 1) == N
    assert (total(lambda x, y: x), total(lambda x, y: x * x)) == (53, 295)
    assert (total(lambda x, y: y), total(lambda x, y: y * y)) == (20, 80)
    assert total(lambda x, y: (x - y) ** 2) == 183
    assert total(lambda x, y: y * (x - y)) == 16
    return tuple(
        total(f) for f in [lambda x, y: x > y, lambda x, y: x == y, lambda x, y: x < y]
    )


def main():
    if not __debug__:
        raise RuntimeError("Run without -O to retain certificate checks")
    assert moments(312, 285) == [(53, 295)]
    assert moments(118, 188) == [(20, 80)]
    # For nonnegative x,y the sum of squared differences cannot exceed
    # the sum of both marginal square totals. Parity follows from d² ≡ d mod 2.
    qs = [
        q
        for q in range(1, 295 + 80 + 1, 2)
        if N * q > 33**2 and rounded_root(t2(33, q), 29, 10)
    ]
    assert qs == [183, 185, 187, 189]
    print("sum d², sum y*d, paired t")
    for q in qs:
        cross = (295 - 80 - q) // 2
        assert 2 * cross + q == 295 - 80 and cross <= 16
        print(q, cross, f"{sqrt(t2(33, q)):.6f}")
    examples = [certificate(rows) for rows in EXAMPLES]
    assert examples == [(6, 11, 0), (16, 1, 0), (10, 0, 7)]
    print("positive, tied, negative at sum d² = 183")
    for row in examples:
        print(*row)


if __name__ == "__main__":
    main()

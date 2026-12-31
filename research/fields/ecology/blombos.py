"""Blombos Figure 6B paired density sensitivity. Standard library only."""

from fractions import Fraction as F
from itertools import combinations
from math import comb

# Quadrate, M1, upper M2. Hundredths of plotted finds per litre.
DATA = [
    ("F6d", 146, 155),
    ("F7b", 267, 213),
    ("G6c", 274, 194),
    ("G6d", 245, 123),
    ("G7a", 202, 149),
    ("G7b", 73, 26),
    ("G7d", 104, 62),
    ("H5b", 365, 81),
    ("H5d", 425, 92),
    ("H6b", 498, 233),
    ("H6c", 176, 159),
    ("H6d", 240, 258),
    ("H7a", 76, 106),
    ("H7b", 86, 31),
]
# g/L x 10, reported under each phase's artifact data.
SHELL = (205, 389)


def bound(rounding):
    # x, y = twice the tabulated integers to include half-step rounding.
    rows = [(k, 2 * x - rounding, 2 * y + rounding) for k, x, y in DATA]
    a, b = SHELL
    ratio = F(2 * a + rounding, 2 * b - rounding)
    common, key = min((x - ratio * y, k) for k, x, y in rows)
    small, left = min((x, k) for k, x, y in rows)
    large, right = max((y, k) for k, x, y in rows)
    free = small - ratio * large
    assert common > 0 > free and left != right
    tv = common / (common - free)
    assert (1 - tv) * common + tv * free == 0
    worst = max(ratio * y / x for _, x, y in rows)
    print("half-steps", rounding, "max matched index ratio", f"{float(worst):.5f}")
    print("shared", key, "split", left, right, "min TV", tv, f"{float(tv):.5f}")
    return common, free


def run():
    x = sum(x for _, x, y in DATA)
    y = sum(y for _, x, y in DATA)
    n = len(DATA)
    assert len(set(k for k, _, _ in DATA)) == n == 14
    assert abs(x - 227 * n) < n and abs(y - 135 * n) < n  # cells and mean both rounded
    a, b = SHELL
    print("sums", x, y, "M1 higher", sum(x > y for _, x, y in DATA))
    print(
        "density ratios shell, plots, shell/plots",
        *(f"{v:.5f}" for v in (a / b, x / y, a * y / (b * x))),
    )
    for size in range(1, n + 1):
        outcomes = [
            sum(p - q for _, p, q in sample) for sample in combinations(DATA, size)
        ]
        assert len(outcomes) == comb(n, size)
        print(
            size,
            "of 14, min sum difference",
            min(outcomes),
            "positive",
            sum(v > 0 for v in outcomes),
            "of",
            len(outcomes),
        )
    best = sorted(DATA, key=lambda row: row[1] - row[2], reverse=True)[:3]
    print(
        "top three",
        *(k for k, _, _ in best),
        sum(p - q for _, p, q in best),
        "of",
        x - y,
    )
    for rounding in (0, 1):
        common, free = bound(rounding)
        print(
            "gaps x denominator", common * (2 * b - rounding), free * (2 * b - rounding)
        )


if __name__ == "__main__":
    run()

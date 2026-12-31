"""Positive propulsive work on two vertical legs. Synthetic sensitivity grid."""

from itertools import pairwise, product
from math import log1p

import numpy as np

G = 9.81
RHO = 1025
H = 101325 / (G * RHO)
SHIFT = 0.5 * G * (1 - RHO / 1900)


def positive(depth, a, b):
    # Integral of positive part of a + b/(1+z/H). At most one zero.
    edges = [0, depth]
    if a != 0:
        zero = -H * (b / a + 1)
        if 0 < zero < depth:
            edges.insert(1, zero)
    return sum(
        max(0, a * (y - x) + b * H * log1p((y - x) / (H + x)))
        for x, y in pairwise(edges)
    )


def legs(depth, litres, net, down, up, catch, shift):
    # net is net upward force at zero depth before shift or catch.
    gas = litres * RHO * G / 1000
    fixed = net + shift - gas
    return np.array(
        [positive(depth, down + fixed, gas), positive(depth, up + catch - fixed, -gas)]
    )


def check():
    for d, l, n, x, y, c in product(
        [3.7, 6.9], [3, 6], [-10, 0, 20, 40], [0, 10], [0, 20], [0, 10]
    ):
        z = (np.arange(10000) + 0.5) * d / 10000
        buoy = n + SHIFT - l * RHO * G / 1000 * z / (H + z)
        expected = d * np.maximum(0, [x + buoy, y + c - buoy]).mean(axis=1)
        np.testing.assert_allclose(
            legs(d, l, n, x, y, c, SHIFT), expected, atol=1e-6, rtol=0
        )


def main():
    check()
    print(
        "Depth, surface support N, catch N | baseline descent ascent J | changes descent ascent total J"
    )
    for d, n, c in product((3.7, 6.9), (-10, 10, 30), (0, 15)):
        args = (d, 5, n, 10, 10, c)
        ref = legs(*args, 0)
        delta = legs(*args, SHIFT) - ref
        print(
            d,
            n,
            c,
            *[
                f"{v:+.3f}" if abs(v) > 1e-8 else "0"
                for v in [*ref, *delta, delta.sum()]
            ],
        )
    print("Depth, shift N | cheaper unchanged costlier | range of total change J")
    for d, shift in product((3.7, 6.9), (0.019 * G * (1 - RHO / 1900), SHIFT, 0.5 * G)):
        changes = []
        for l, n, x, y, c in product(
            (3, 4, 5, 6), range(-10, 31, 5), (5, 10, 20), (5, 10, 20), (0, 5, 15)
        ):
            args = (d, l, n, x, y, c)
            a, b = legs(*args, shift) - legs(*args, 0)
            assert -1e-8 <= a <= shift * d + 1e-8 and -shift * d - 1e-8 <= b <= 1e-8
            changes.append(a + b)
        val = np.array(changes)
        print(
            d,
            round(shift, 4),
            int(sum(val < -1e-8)),
            int(sum(abs(val) <= 1e-8)),
            int(sum(val > 1e-8)),
            round(min(val), 4),
            round(max(val), 4),
        )


if __name__ == "__main__":
    main()

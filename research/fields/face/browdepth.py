"""Sardi et al., doi:10.1002/jmor.20817, Table 6, selected correlations.
G total depth, A cavity depth, B remaining bone, V cube root of volume.
"""

from fractions import Fraction as F
from math import sqrt

# Signed thousandths: GA GB AB VG VA VB
ROWS = {
    "simple": (328, 459, -658, 422, 667, -319),
    "age": (291, 472, -673, 342, 698, -392),
    "age+vault": (248, 522, -691, 295, 652, -355),
}


def det(a, b, c):
    return 1 - a * a - b * b - c * c + 2 * a * b * c


def extreme(row, d):
    # For two positive and one negative correlation, every term
    # subtracted from 1 increases with any absolute magnitude.
    x, y, z = row[:3]
    return det(x + d, y + d, z - d)


def partial(p, q, r):
    return float(p - q * r) / sqrt((1 - q * q) * (1 - r * r))


def bounds(p, q, r, d):
    # p = V with target, q = V with A, r = target with A
    assert q > d and abs(r) > d and max(abs(r), q) + d < 1
    products = [(q + i * d) * (r + j * d) for i in (-1, 1) for j in (-1, 1)]
    lo, hi = p - d - max(products), p + d - min(products)
    assert lo > 0
    return (
        float(lo) / sqrt((1 - (q - d) ** 2) * (1 - (abs(r) - d) ** 2)),
        float(hi) / sqrt((1 - (q + d) ** 2) * (1 - (abs(r) + d) ** 2)),
    )


def movement(row):
    # Bracket minimum maximum cell change in units of one millionth.
    l, h = 0, 50000
    assert extreme(row, 0) > 0 > extreme(row, F(h, 10**6))
    while h - l > 1:
        m = (l + h) // 2
        if extreme(row, F(m, 10**6)) > 0:
            l = m
        else:
            h = m
    return l, h


def main():
    d = F(1, 2000)
    for k, raw in ROWS.items():
        row = tuple(F(v, 1000) for v in raw)
        x, y, z, g, a, b = row
        print(
            k,
            "determinant and lower bound after rounding",
            float(det(x, y, z)),
            float(extreme(row, d)),
        )
        print("distance to singular depth matrix (millionths)", movement(row))
        for name, p, r in [("G", g, x), ("B", b, z)]:
            lo, hi = bounds(p, a, r, d)
            print(
                name, "given A: %.6f enclosure %.6f %.6f" % (partial(p, a, r), lo, hi)
            )
        print("A given G: %.6f, B given G: %.6f" % (partial(a, g, x), partial(b, g, y)))
        print("B given A minimum numerator", b - d - (a - d) * (z + d))


if __name__ == "__main__":
    main()

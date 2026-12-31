"""Invert selection in the Binford sample and decompose the shore contrast."""

from fractions import Fraction as F

# B004 aquatic and other, counts of B034 specialists and nonspecialists
# from coastal.txt (25 km). No fossil survival rate is inferred here.
near = ((38, 38), (2, 15))
far = ((18, 23), (22, 183))


def fraction(groups, relative_retention):
    # Recorded odds = original odds times relative inclusion probability.
    a, b = map(sum, zip(*groups))
    return a / (a + relative_retention * b)


def mix(rows):
    n = sum(a + b for a, b in rows)
    return [F(a + b, n) for a, b in rows], [F(a, a + b) for a, b in rows]


p, a = mix(near)
q, b = mix(far)
composition = sum((x - y) * (u + v) / 2 for x, y, u, v in zip(p, q, a, b))
within = sum((x + y) * (u - v) / 2 for x, y, u, v in zip(p, q, a, b))
assert composition + within == F(40, 93) - F(40, 246)
print(
    "percentage points, composition and within-economy",
    round(100 * float(composition), 3),
    round(100 * float(within), 3),
)
print("relative retention near, inferred near, gap vs unchanged farther")
for ratio in (F(1, 4), F(1, 2), F(1), F(2), F(206, 53), F(4), F(8)):
    n = fraction(near, ratio)
    f = fraction(far, F(1))
    print(ratio, round(float(n), 4), round(float(n - f), 4))
assert fraction(near, F(206, 53)) == fraction(far, F(1))

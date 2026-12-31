"""Sensitivity of bending resistance to corpus proportions at the first molar."""

from itertools import product
from math import cos, hypot, pi, sin, sqrt

# Published Table 3. Alternative pairs are minimum dimensions vs internal
# height and breadth parallel to occlusion. Parentheses in source imply uncertainty.
pairs = {
    "13400": [(30.5, 18), (31, 18.5)],
    "16424": [(22, 12)],
    "41815": [(33, 16), (33, 17)],
}


def section(h, b, q, angle):
    # Similar concentric inner ellipse at q times the outer linear dimensions.
    area = pi * b * h * (1 - q * q) / 4
    zx = pi * b * h * h * (1 - q**4) / 32
    zy = pi * h * b * b * (1 - q**4) / 32
    theta = angle * pi / 180
    z = 1 / hypot(cos(theta) / zx, sin(theta) / zy)
    return area, z


print("KRM | height breadth | 100*b/h | solid area | Z0 Z90")
for k, values in pairs.items():
    for h, b in values:
        print(
            k,
            h,
            b,
            *[
                round(x, 2)
                for x in (100 * b / h, *section(h, b, 0, 0), section(h, b, 0, 90)[1])
            ],
        )


def ratio(large, small, angle, equal):
    a, z = section(*large, angle)
    c, w = section(*small, angle)
    return z / w * (sqrt(c / a) ** 3 if equal else 1)


for k in ("13400", "41815"):
    for err in (0, 1, 2):

        def cases(key, e=err):
            return [
                (h + dh, b + db, q)
                for (h, b), dh, db, q in product(
                    pairs[key], sorted({-e, e}), sorted({-e, e}), (0, 0.5, 0.75)
                )
            ]

        for equal in (False, True):
            vals = [
                ratio(l, s, t, equal)
                for l, s, t in product(cases(k), cases("16424"), range(0, 91, 5))
            ]
            print(
                k,
                "vs 16424 | endpoint perturbation mm",
                err,
                "| equal area",
                equal,
                "| cases",
                len(vals),
                "| range",
                round(min(vals), 3),
                round(max(vals), 3),
            )
# Equal shape, any scale. Equal material area, opposite principal-axis effects.
for t in range(0, 91, 5):
    assert abs(ratio((44, 24, 0.5), (22, 12, 0.5), t, False) - 8) < 1e-10
    assert abs(ratio((44, 24, 0.5), (22, 12, 0.5), t, True) - 1) < 1e-10
print(
    "41815 vs 16424 | first available dimensions, equal area, common q, 0 and 90 degrees"
)
print(*[round(ratio((33, 16, 0.5), (22, 12, 0.5), t, True), 3) for t in (0, 90)])

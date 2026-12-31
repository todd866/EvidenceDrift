"""Reconstruct the registry margins. No patient records. Percentages use published rounding."""

from math import comb, hypot, sqrt

# WA 2015 report Fig 11h. Annual admissions, no assumption of distinct people across years.
PERTH = [(528, 830), (552, 830), (552, 891), (623, 1018), (683, 1119), (713, 1160)]
# WA Fig 11f, consecutive age groups from <15 to 85+, stacked ISS strata.
AGES = [
    (3, 2, 0),
    (70, 44, 20),
    (66, 49, 10),
    (55, 27, 8),
    (57, 34, 7),
    (50, 26, 5),
    (50, 34, 4),
    (31, 28, 3),
    (20, 10, 0),
]
# PMC3464123 Fig 1. I=ISS>15 (also NISS>15), N=only NISS>15,
# E=death by 30 days or proximal penetration, C=ICU severity. (team, no team)
CELLS = {
    "I": (147, 79),
    "IE": (63, 7),
    "IC": (135, 22),
    "IEC": (15, 2),
    "N": (51, 51),
    "NE": (1, 0),
    "NC": (7, 5),
    "E": (36, 8),
    "C": (8, 4),
    "": (626, 117),
}
# Table 4. major count, undertriage and overtriage in tenths of a percent.
TABLE = {
    "I": (470, 234, 669),
    "IE": (515, 229, 635),
    "IEC": (539, 236, 622),
    "IN": (585, 284, 615),
    "INE": (629, 277, 582),
    "INEC": (641, 278, 575),
    "E": (132, 129, 894),
    "EC": (313, 153, 757),
}


def counts(select):
    return tuple(
        sum(pair[i] for cell, pair in CELLS.items() if select(cell)) for i in (0, 1)
    )


def reconstruct():
    calls, _ = counts(lambda c: True)
    out = {}
    for union in TABLE:
        yes, no = counts(lambda c, union=union: bool(set(c) & set(union)))
        out[union] = (
            yes + no,
            (2000 * no + yes + no) // (2 * (yes + no)),
            (2000 * (calls - yes) + calls) // (2 * calls),
        )
    return out


def fisher(a, b, c, d):
    # two-sided fixed-margin test by probability ordering, with ties
    r = a + b

    def weight(x):
        return comb(a + c, x) * comb(b + d, r - x)

    obs = weight(a)
    return sum(
        w
        for x in range(max(0, r - b - d), min(a + c, r) + 1)
        if (w := weight(x)) <= obs
    ) / comb(a + b + c + d, r)


def difference(a, n, b, m):
    """Independent strata, Newcombe hybrid score difference, no continuity correction."""

    def wilson(k, total):
        z = 1.95996398454
        p = k / total
        center = (k + z * z / 2) / (total + z * z)
        h = z * sqrt(k * (1 - p) + z * z / 4) / (total + z * z)
        return center - h, center + h

    l, u = wilson(a, n)
    v, w = wilson(b, m)
    p, q = a / n, b / m
    return [
        round(100 * x, 3)
        for x in (p - q, p - q - hypot(p - l, w - q), p - q + hypot(u - p, q - v))
    ]


def kpi(d, miss):
    # rounds to 96.7% with nearest tenth, half up
    return d > 0 and 1933 * d <= 2000 * (d - miss) < 1935 * d


def sydney():
    # Candidate tables under the interpretation in registry.md, round half up.
    def agree(k, n, p):
        return (2 * p - 1) * n <= 200 * k < (2 * p + 1) * n

    for a in range(469):
        if not agree(a, 468, 34):
            continue
        for b in range(677):
            if (
                agree(b, 676, 5)
                and agree(a, a + b, 83)
                and agree(676 - b, 1144 - a - b, 68)
                and agree(b, 1144, 3)
                and agree(468 - a, 1144, 27)
            ):
                yield a, b


if __name__ == "__main__":
    assert reconstruct() == TABLE
    print("Stavanger activated and no activation", counts(lambda c: True))
    y, x = counts(lambda c: "N" in c)
    v, u = counts(lambda c: "I" in c)
    print(
        "Added vs original, pp and 95% CI",
        difference(x, x + y, u, u + v),
        "Fisher",
        fisher(x, y, u, v),
    )
    print("Added with E or C", counts(lambda c: "N" in c and ("E" in c or "C" in c)))
    print("Westmead pp and 95% CI", difference(7, 113, 7, 107))
    print("Perth", list(map(sum, zip(*PERTH))), list(map(sum, AGES)))
    print("Possible 37 miss denominators", min(d for d in range(1, 2001) if kpi(d, 37)))
    print(
        "Max misses at <=713",
        max(m for d in range(1, 714) for m in range(38) if kpi(d, m)),
    )
    print("Two-tier feasible full and consult composite counts", list(sydney()))

"""Recount two published aggregate fracture studies without linking patients."""

import re
from hashlib import sha256
from itertools import product
from math import sqrt
from subprocess import check_output
from xml.etree import ElementTree as ET

from scipy.stats import fisher_exact


def tables(pmc, digest):
    base = f"https://pmc-oa-opendata.s3.amazonaws.com/PMC{pmc}.1/"
    raw = check_output(["curl", "-fsSL", "--retry", "2", base + f"PMC{pmc}.1.xml"])
    assert sha256(raw).hexdigest() == digest
    x = ET.fromstring(raw)
    return [
        [[" ".join("".join(c.itertext()).split()) for c in r] for r in t.iter("tr")]
        for t in x.iter("table-wrap")
    ]


def wilson(y, n):
    z = 1.95996398454
    p = y / n
    w = z**2 / n
    h = z * sqrt(p * (1 - p) / n + w / (4 * n))
    return (p + w / 2 - h) / (1 + w), (p + w / 2 + h) / (1 + w)


def compare(label, y, n, x, m):
    a, b = y / n, x / m
    l, u = wilson(y, n)
    lo, hi = wilson(x, m)
    diff = a - b
    p = fisher_exact([[y, n - y], [x, m - x]]).pvalue
    print(
        label,
        f"{y}/{n} vs {x}/{m} | difference pp {100 * diff:.2f} [{100 * (diff - sqrt((a - l) ** 2 + (hi - b) ** 2)):.2f}, {100 * (diff + sqrt((u - a) ** 2 + (b - lo) ** 2)):.2f}] Fisher {p:.5g}",
    )


def classes(all_cases, central, peripheral):
    n, y = map(int, all_cases[1:3])
    assert central[1] == peripheral[1] == all_cases[1]
    c, p = int(central[2]), int(peripheral[2])
    parts = (n - y, y - p, y - c, c + p - y)
    assert min(parts) >= 0 and sum(parts) == n
    return parts


def totals(rows):
    return tuple(map(sum, zip(*rows, strict=True)))


def allocations(a, w, t):
    # At each injury level j, how many of the wall cases are assaults?
    return product(
        *(
            range(max(0, x + y - z), min(x, y) + 1)
            for x, y, z in zip(a, w, t, strict=True)
        )
    )


def bound(name, a, w, t):
    intersections = list(allocations(a, w, t))
    positives = [sum(i[1:]) for i in intersections]
    wall_totals = [sum(i) for i in intersections]
    # Compare retinal changes for assault versus other mechanisms separately
    # among those with and without a particular recorded wall fracture.
    gaps = []
    for i in intersections:
        margins = []
        for both, wall in [
            (i, w),
            (tuple(x - y for x, y in zip(a, i)), tuple(x - y for x, y in zip(t, w))),
        ]:
            exposed = sum(both)
            unexposed = sum(wall) - exposed
            if exposed and unexposed:
                margins.append(
                    sum(both[1:]) / exposed
                    - (sum(wall[1:]) - sum(both[1:])) / unexposed
                )
        if len(margins) == 2:
            gaps.append(margins)
    print(
        name,
        "all",
        min(wall_totals),
        max(wall_totals),
        "injured",
        min(positives),
        max(positives),
        "complete contrasts",
        len(gaps),
        "of",
        len(intersections),
    )
    print(
        "gap with and without wall",
        *[f"{min(v):.4f}..{max(v):.4f}" for v in zip(*gaps)],
        "both nonpositive",
        sum(max(g) <= 0 for g in gaps),
    )


def bronx():
    one, two, three, four, _ = tables(
        11575742, "a3e7f1363b89695297e2cefc0a1f31bba6d3fa8cdd9740908ec3a92edb2ed17d"
    )
    groups = {
        two[j][0]: classes(two[j], three[j + 1], three[j + 7]) for j in range(1, 6)
    }
    walls = {two[j][0]: classes(two[j], four[j - 5], four[j]) for j in range(7, 11)}
    t = totals(groups.values())
    assert t == (163, 8, 22, 11)
    print("Bronx: neither, central only, peripheral only, both", t)
    for name, row in (groups | walls).items():
        print(name, *row)
    a = groups["Assault"]
    f = groups["Falls"]
    for name, ids in [
        ("any", (1, 2, 3)),
        ("central", (1, 3)),
        ("peripheral", (2, 3)),
        ("both", (3,)),
    ]:
        compare(name, sum(a[j] for j in ids), sum(a), sum(f[j] for j in ids), sum(f))
    print("assault vs all others OR", round(35 * 77 / (86 * 6), 3))

    # Up to 15 excluded, conservatively count added assaults as unaffected,
    # added falls as affected. Others do not alter this comparison.
    def worst(n):
        return min(35 / (121 + i) - (1 + n - i) / (49 + n - i) for i in range(n + 1))

    print(
        "worst gap after 15 exclusions",
        round(worst(15), 4),
        "first reversal",
        next(n for n in range(100) if worst(n) <= 0),
    )
    counts = {int(r[0]): int(r[1]) for r in one if r[0] in ("1", "2", "3", "4")}
    assert sum(counts.values()) == sum(t)
    print(
        "wall entries from multiplicities and location counts",
        sum(k * v for k, v in counts.items()),
        sum(map(sum, walls.values())),
    )
    for name, row in walls.items():
        bound(name, a, row, t)


def second():
    two = tables(
        6834889, "2b5df19f2fe068ba66a5f8a0d8e31e5a8d94c48461d74990793dc129fa16e321"
    )[1]

    def counts(row):
        n, *values = [int(re.match(r"\d+", s)[0]) for s in row[1:6]]
        assert n == sum(values)
        return values

    start = next(i for i, row in enumerate(two) if row[0] == "Assault")
    groups = {r[0]: counts(r) for r in two[start : start + 5]}
    t = totals(groups.values())
    assert t == (129, 225, 87, 71)
    print("Second cohort: none, mild, moderate, severe", t)
    a, f = groups["Assault"], groups["Fall"]
    for j, key in enumerate(["any", "moderate or severe", "severe"], 1):
        compare(key, sum(a[j:]), sum(a), sum(f[j:]), sum(f))
    roof = next(i for i, r in enumerate(two) if r[0].startswith("Roof"))
    w = totals(counts(r) for r in two[roof + 1 : roof + 4])
    print(
        "roof",
        w,
        "possible severe assault and roof",
        sorted({i[-1] for i in allocations(a, w, t)}),
    )


if __name__ == "__main__":
    bronx()
    second()

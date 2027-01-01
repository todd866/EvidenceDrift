"""Aggregate-only sensitivity, no patient data. Standard library."""

from fractions import Fraction as F
from math import lcm, log, exp, sqrt
from hashlib import sha256
from pathlib import Path
from urllib.request import urlopen
import xml.etree.ElementTree as ET

name = "PMC12570484.1.xml"
p = Path(name)
data = (
    p.read_bytes()
    if p.exists()
    else urlopen(
        "https://pmc-oa-opendata.s3.amazonaws.com/PMC12570484.1/" + name, timeout=45
    ).read()
)
if (
    sha256(data).hexdigest()
    != "ec0ebd4224820c7759a5cb05b570250ff9434751ef859258a2a61fc7568f0080"
):
    raise ValueError(name)
row = next(
    r
    for r in ET.fromstring(data).find(".//table-wrap[@id='Tab6']").iter("tr")
    if "Atkins" in "".join(r.itertext())
)
assert "45/305 vs. 32/443" in "".join(row.itertext())
# Atkins, Table 1 and MACE analysis. Statin first throughout.
odds = 45 * 411 / (260 * 32)
se = sqrt(sum(1 / x for x in [45, 260, 32, 411]))
print("review OR", odds, exp(log(odds) - 1.96 * se), exp(log(odds) + 1.96 * se))
print("crude pp", 100 * (45 / 305 - 32 / 443))
assert [i for i in range(497) if 5115 * 496 <= 10000 * i < 5125 * 496] == [254]


def check(h, g):
    # CAD, other high, lower. h,g are high-risk totals by exposure.
    A = [137, h - 137, 305 - h]
    B = [79, g - 79, 443 - g]

    def diff(t, c):
        return (
            sum((u + v) * (F(i, u) - F(j, v)) for i, j, u, v in zip(t, c, A, B)) / 748
        )

    def contrast(k, x, y):
        return diff([45 - k - x, x, k], [21 + k - y, y, 11 - k])

    base = contrast(0, 0, 0)
    coefs = [base] + [contrast(*t) - base for t in [(1, 0, 0), (0, 1, 0), (0, 0, 1)]]
    D = lcm(*(z.denominator for z in coefs))
    print(A, B, "numerator", [int(z * D) for z in coefs], "denominator", D)
    binary = [
        (
            (h + g) * (F(45 - k, h) - F(21 + k, g))
            + (748 - h - g) * (F(k, A[2]) - F(11 - k, B[2]))
        )
        / 748
        for k in range(12)
    ]
    print("binary pp", float(min(binary) * 100), float(max(binary) * 100))
    vals = [
        (base + k * coefs[1] + x * coefs[2] + y * coefs[3], k, x, y)
        for k in range(12)
        for x in range(46 - k)
        for y in range(22 + k)
    ]
    print(len(vals), "nonpositive", sum(r[0] <= 0 for r in vals))
    for v, k, x, y in (min(vals), max(vals), min(r for r in vals if r[0] > 0)):
        assert contrast(k, x, y) == v
        print(float(v * 100), k, x, y)


check(254, 242)
check(305 - 21 - 31, 443 - 113 - 89)

# Figure 3 rates from the 2026 review, with the displayed tau squared held fixed.
import numpy as np


def pinned(id, name, digest, local):
    p = Path(local)
    b = (
        p.read_bytes()
        if p.exists()
        else urlopen(
            f"https://pmc-oa-opendata.s3.amazonaws.com/PMC{id}.1/{name}", timeout=45
        ).read()
    )
    if sha256(b).hexdigest() != digest:
        raise ValueError(name)
    return b


pinned(
    12882525,
    "40959_2025_439_Fig3_HTML.jpg",
    "056bb9b1c5cd2d056ec9f333fc07899ddbc09f17d72f1b2731995a60f74d721b",
    "cardio3.jpg",
)
alvi = ET.fromstring(
    pinned(
        9367378,
        "PMC9367378.1.xml",
        "1e544ba7f586d4176351d3313560c7e16e56f50fe739f532fff824e91e6db145",
        "PMC9367378.1.xml",
    )
)
table = list(alvi.iter("table-wrap"))[7]
assert ["".join(c.itertext()).strip() for c in list(table.iter("tr"))[-1]] == [
    "23",
    "53",
    "45 (15.5%)",
    "27",
    "139",
    "123 (17%)",
]
x, t, y, u = np.array(
    [
        [376, 6779.7, 160, 2270],
        [73, 1807.2, 121, 1807.2],
        [50, 497, 29, 342.88],
        [53, 1900.8, 139, 4771.8],
        [45, 518.5, 32, 753.1],
    ]
).T
assert np.allclose(
    [t[3], u[3], t[4], u[4]], [288 * 6.6, 723 * 6.6, 305 * 1.7, 443 * 1.7]
)
z = np.log(x * u / (t * y))
w = 1 / (1 / x + 1 / y + 0.1666)
print("IRRs", np.exp(z), "weights", w / w.sum())
for ratio in [np.exp(z[3]), 23 / 27, 22.5 / 27.5, 23.5 / 26.5]:
    z[3] = np.log(ratio)
    print(
        "Alvi and pool",
        ratio,
        np.exp(
            np.average(z, weights=w) + np.array([0, -1.96, 1.96]) / np.sqrt(w.sum())
        ),
    )

import hashlib
import re
import sys
import xml.etree.ElementTree as ET
from itertools import product
from math import comb, prod
from pathlib import Path
from statistics import median
from typing import NamedTuple

import pymupdf
from scipy.stats import fisher_exact

import atacama


class Sample(NamedTuple):
    coast: bool
    early: bool
    dental: bool
    injured: bool
    sr: int


def read(root):
    pdf = (root / "azapa.pdf").read_bytes()
    xml = (root / "ata.xml").read_bytes()
    assert (
        hashlib.sha256(pdf).hexdigest()
        == "55f01394dc4904d005865cc63a5094595e5c2b0c552c94ed08a22432f2bb1824"
    )
    assert (
        hashlib.sha256(xml).hexdigest()
        == "9052074c12fa9d85c08483d3eaaaa6209da38ed5cbf8eaa9198a94aa23ed440f"
    )
    with pymupdf.open(stream=pdf, filetype="pdf") as doc:
        pages = [" ".join(doc[i].get_text().split()) for i in [14, 15]]
        scope = " ".join(doc[5].get_text().split())
        assert re.findall(r"\((\d+/\d+)\)", scope)[:3] == ["26/166", "20/89", "6/77"]
        assert "54% (n = 14)" in scope and "46% (n = 12)" in scope
    text = " ".join(pages)
    valley = re.findall(
        r"0\.(70\d{4}) (Negative|Trauma) (.*?) Adult ([MF]) Azapa (Early|Late)", text
    )
    v = [
        Sample(False, e == "Early", t != "Bone", p == "Trauma", int(s))
        for s, p, t, _, e in valley
    ]
    rows = [
        ["".join(c.itertext()).strip() for c in r]
        for r in list(ET.fromstring(xml).iter("table-wrap"))[1].iter("tr")
    ][1:]
    for site in ("Quiani 7", "Morro 1-6D", "Playa Miller 7"):
        g = [z for z in rows if z[0] == site and "Formative" in z[8]]
        assert (len(g), sum(z[3] == "Trauma" for z in g)) == {
            "Quiani 7": (13, 2),
            "Morro 1-6D": (11, 1),
            "Playa Miller 7": (13, 12),
        }[site]
    c = [
        Sample(
            True,
            z[8] == "Early Formative",
            z[4].startswith(("M", "I", "P")) and not z[4].startswith("Phalanx"),
            z[3] == "Trauma",
            int(z[2].split(".")[1]),
        )
        for z in rows
        if "Formative" in z[8]
    ]
    animals = {
        k: [int(z[2].split(".")[1]) for z in rows if z[-1] == k + " fauna"]
        for k in ("marine", "terrestrial")
    }
    assert max(animals["terrestrial"]) == 707402 and min(animals["marine"]) == 709136
    assert (len(c), len(v)) == (39, 69)
    assert all(706000 < z.sr < 710000 for z in c + v)
    return c + v, animals


def groups(a):
    return [[z for z in a if z.coast == k] for k in [True, False]]


def score(a):
    c, v = groups(a)
    assert c and v
    return sum(2 * (i.sr > j.sr) + (i.sr == j.sr) for i in c for j in v), 2 * len(
        c
    ) * len(v)


def interaction(cells):
    # exact two-sided test of no sex x region interaction on injury odds
    sizes = [n for k, n in cells]
    a, b, c, d = [k for k, n in cells]

    def weight(i):
        return prod(
            comb(n, k) if 0 <= k <= n else 0
            for n, k in zip(sizes, [a + i, b - i, c - i, d + i], strict=True)
        )

    ws = [weight(i) for i in range(-a, sizes[0] - a + 1)]
    return sum(v for v in ws if v <= weight(0)) / sum(ws)


def trauma(coast):
    print("cranial counts and any, healed, around death and sex contrast")
    v = atacama.visible(atacama.sample(coast, 1))
    c = [
        (sum(z.cranial for z in v if z.sex == s), sum(z.sex == s for z in v))
        for s in ("M", "F")
    ]
    print("coast M F", c)
    print(
        "interaction inventory and prose",
        *(
            f"{interaction(e + [(20, 89), (6, 77)]):.5f}"
            for e in [c, [(8, 37), (7, 40)]]
        ),
    )
    for label, field, k in [
        ("any", "cranial", 26),
        ("healed", "healed", 12),
        ("around death", "acute", 14),
    ]:
        n = sum(getattr(z, field) and z.cranial for z in v)
        print(
            label,
            n,
            len(v),
            k,
            166,
            f"{fisher_exact([[n, len(v) - n], [k, 166 - k]]).pvalue:.5f}",
        )
    for site in ["Quiani-7", "Morro-1/6D", "Playa Miller-7"]:
        g = [z for z in atacama.sample(coast, 1) if z.site == site]
        print("trauma inventory", site, len(g), sum(z.positive for z in g))


def report(root):
    a, animals = read(root)
    trauma(atacama.read(root / "s1.xlsx"))
    print("isotope table n, injured, median x 1e6, above land, closer to marine")
    for name, g in zip(["coast", "valley"], groups(a), strict=True):
        for key, h in [
            ("all", g),
            ("dental", [z for z in g if z.dental]),
            ("bone", [z for z in g if not z.dental]),
        ]:
            print(
                name,
                key,
                len(h),
                sum(z.injured for z in h),
                median(z.sr for z in h),
                sum(z.sr > 707402 for z in h),
                sum(z.sr > 708269 for z in h),
            )
        for early in [True, False]:
            h = [z for z in g if z.early == early]
            print(name, "early" if early else "late", len(h), sum(z.injured for z in h))
    print(
        "valley cutoffs 707402, 707404, 707485",
        *[sum(z.sr > k for z in groups(a)[1]) for k in [707402, 707404, 707485]],
    )
    dental = [z for z in a if z.dental]
    print("dental comparisons, coast and valley n, coast higher with ties split")
    u = v = 0
    for early, inj in product([True, False], repeat=2):
        h = [z for z in dental if z.early == early and z.injured == inj]
        print(early, inj, *map(len, groups(h)), end=" ")
        if all(groups(h)):
            x, y = score(h)
            u += x
            v += y
            print(f"{x / y:.4f}")
        else:
            print("no comparison")
    print(
        "matched, pooled",
        u,
        v,
        f"{u / v:.4f}",
        f"{score(dental)[0] / score(dental)[1]:.4f}",
    )
    for h in groups(dental):
        checks = [
            sum(2 * z.sr > l + m for z in h)
            for l, m in product(animals["terrestrial"], animals["marine"])
        ]
        print("all 54 animal pair midpoints", min(checks), max(checks), len(h))


if __name__ == "__main__":
    report(Path(sys.argv[1]))

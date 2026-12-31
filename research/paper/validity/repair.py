"""Audit reported marginal totals and compute conditional repair sets."""

import csv
import gzip
import random
import re
import sys
from fractions import Fraction
from hashlib import sha256
from math import comb
from pathlib import Path

from defusedxml.ElementTree import fromstring
from evaluation.citation_paths import labels, paths, text


def fisher(a, n, m, d):
    """Two-sided Fisher by probability ordering, event count a in first of n,m."""
    if not (0 <= a <= n and 0 <= d - a <= m):
        raise ValueError("bad table")
    weight = comb(n, a) * comb(m, d - a)
    return Fraction(
        sum(
            w
            for i in range(max(0, d - m), min(n, d) + 1)
            if (w := comb(n, i) * comb(m, d - i)) <= weight
        ),
        comb(n + m, d),
    )


def repairs(a, b, n, m, d):
    if not (n > 0 and m > 0 and 0 <= a <= n and 0 <= b <= m and 0 <= d <= n + m):
        raise ValueError("bad margins")
    for x in range(max(0, d - m), min(n, d) + 1):
        if abs(x - a) + abs(d - x - b) == abs(d - a - b):
            yield x, d - x, Fraction(x, n) - Fraction(d - x, m), fisher(x, n, m, d)


def audit(root):
    tables = [
        [[text(c) for c in row] for row in tbl.findall(".//tr")]
        for tbl in root.findall(".//table-wrap")
    ]
    overview, measures, split = tables[:3]
    assert (
        overview[5][:2] == ["In-hospital mortality", "No"] and overview[6][0] == "Yes"
    )
    alive, deaths = int(overview[5][2]), int(overview[6][1])
    blocks = {}
    for row in split[3:]:
        if len(row) == 8:
            key = row.pop(0)
            blocks[key] = []
        if len(row) == 7 and row[1].isdigit() and row[4].isdigit():
            blocks[key].append((row[0], int(row[1]), int(row[4])))
    groups = {
        k: [sum(x[1] for x in v), sum(x[2] for x in v)] for k, v in blocks.items() if v
    }
    assert all(sum(v) == alive + deaths for v in groups.values())
    minima = {r[0]: int(r[-1]) for r in measures if r[0] in ("Age", "PESI")}
    assert measures[0][-1] == "Minimum"
    (no, s0, d0), (yes, s1, d1) = blocks["Associatedinfections"]
    assert (no, yes) == ("No", "Yes")
    assert len(groups) == 15 and (alive, deaths) == (439, 99)
    assert {k: v for k, v in groups.items() if v != [alive, deaths]} == {
        "Thrombuslocation": [438, 100],
        "Associatedinfections": [436, 102],
    }
    assert minima == {"Age": 20, "PESI": 7}
    print("margins", alive, deaths, groups, "minimum", minima)
    for x, y, rd, p in repairs(d1, d0, s1 + d1, s0 + d0, deaths):
        print("repair", x, y, round(100 * float(rd), 4), round(float(p), 7))
    return groups


def collect(t):
    items = []
    with Path(__file__).with_name("edition_routes.csv").open() as f:
        for r in csv.DictReader(f):
            p = r["citing_pmid"]
            raw = gzip.decompress((t / "xml" / (p + ".xml.gz")).read_bytes())
            if sha256(raw).hexdigest() != r["xml_sha256"]:
                raise ValueError(p)
            a = fromstring(raw)
            if p == "42074941":
                audit(a)
            if p == "39234229":
                sections = [
                    sec
                    for sec in a.findall(".//sec")
                    if any(
                        "0.83, 95% CI, 0.70 to 0.99" in text(v)
                        and any(
                            ref.get("rid") == r["ref"] for ref in v.findall(".//xref")
                        )
                        for v in sec.findall("./p")
                    )
                ]
                assert len(sections) == 2 and any(
                    "CAP in ICU" in text(sec.find("title"))
                    and "5-7 days (1A)" in text(sec)
                    for sec in sections
                )
            for i, x in enumerate(paths(a, labels(a))[r["ref"]]):
                s = x["excerpt"]
                k = s.index("⟦")
                items.append((p, i, s[max(0, k - 350) : k + 250]))
    random.Random(9942).shuffle(items)
    return [
        (j, p, i)
        for j, (p, i, s) in enumerate(items)
        if re.search("mortal|surviv|death|fatal|died|lethal", s, re.IGNORECASE)
    ]


if __name__ == "__main__":
    rows = collect(Path(sys.argv[1]))
    print(len(rows), len({p for _, p, _ in rows}))
    if len(sys.argv) > 2:
        with open(sys.argv[2]) as f:
            assert rows == [
                (int(r["index"]), r["pmid"], int(r["occurrence"]))
                for r in csv.DictReader(f)
            ]

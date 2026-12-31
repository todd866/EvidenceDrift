"""Aggregate checks on two archival formats of the same accepted manuscript."""

from hashlib import sha256
from io import BytesIO
from itertools import product
from math import comb, prod
from subprocess import check_output
from xml.etree import ElementTree as ET
from zipfile import ZipFile

import pymupdf
from scipy.stats import chi2, chi2_contingency

pdf = "https://nora.nerc.ac.uk/id/eprint/522049/1/Loftus_etal_postreview.pdf"
doc = "https://www.repository.cam.ac.uk/bitstreams/eb4953ac-ad41-4c6e-8210-0768a8c67e41/download"


def fetch(url, digest):
    b = check_output(["curl", "-fsSL", "--retry", "2", "--max-time", "90", url])
    assert sha256(b).hexdigest() == digest
    return b


def counts():
    data = fetch(
        doc, "3257ac7426b8f336066135addd66862aa0bfb4636d223a11e99ea8c55321d934"
    )
    with ZipFile(BytesIO(data)) as z:
        tree = ET.fromstring(z.read("word/document.xml"))
    tables = tree.findall(".//{*}tbl")

    def rows(tab):
        return [
            " ".join(" ".join(t.text or "" for t in r.findall(".//{*}t")).split())
            for r in tab.findall(".//{*}tr")
        ]

    levels = rows(tables[-2])[-9:-1]
    result = rows(tables[-1])[-11:]
    raw = fetch(pdf, "53517d991901984cb953965fb5379bfc008dc69c55d1d097f3ee3a8edb471cf3")
    with pymupdf.open(stream=raw, filetype="pdf") as archive:
        for i, rs in [(13, levels), (14, result)]:
            text = " ".join(archive[i].get_text().split()).replace(
                "115- 120", "115-120"
            )
            for row in rs:
                assert row in text, row
    return [int(r.split()[-2]) for r in levels], [
        tuple(map(int, r.split()[-7:])) for r in result
    ]


def total(*rows):
    return tuple(map(sum, zip(*rows, strict=True)))


def exact(a, b):
    # Fisher-Freeman-Halton conditional enumeration, probability ordering.
    margins = total(a, b)

    def weight(row):
        return prod(comb(n, k) for n, k in zip(margins, row, strict=True))

    observed = weight(a)
    denominator = comb(sum(margins), sum(a))
    mass = tail = 0
    for partial in product(*(range(min(n, sum(a)) + 1) for n in margins[:-1])):
        last = sum(a) - sum(partial)
        if 0 <= last <= margins[-1]:
            w = weight((*partial, last))
            mass += w
            if w <= observed:
                tail += w
    assert mass == denominator
    return tail / denominator


def compare(name, a, b):
    print(name, a, b, "exact", round(exact(a, b), 6))
    n = sum(a) + sum(b)
    pearson = chi2_contingency([a, b], correction=False)
    g = chi2_contingency([a, b], correction=False, lambda_="log-likelihood")

    def factor(t):
        return n * sum(1 / v for v in t) - 1

    w = 1 + factor((sum(a), sum(b))) * factor(total(a, b)) / (6 * n * g.dof)
    print(
        "Pearson p, V, Williams G p",
        *(
            round(float(v), 6)
            for v in (
                pearson.pvalue,
                (pearson.statistic / n) ** 0.5,
                chi2.sf(g.statistic / w, g.dof),
            )
        ),
    )


def run():
    levels, rows = counts()
    msa, pp, d, o, s, a, l, k, u, m, i = rows
    print(
        "sample counts by level, Tables 2 and 3",
        levels,
        [r[-1] for r in (d, o, s, a, l, u, m, i)],
    )
    for name, row, parts in [
        ("MSA", msa, (pp, k)),
        ("Pinnacle", pp, (d, o, s, a, l)),
        ("Klasies", k, (u, m, i)),
    ]:
        print(name, "listed", row, "summed", total(*parts))
    assert all(sum(r[2:6]) == r[-1] for r in rows[1:])
    compare("cool/warm site totals", pp[:2], k[:2])
    compare("cool/warm level sums", total(d, o, s, a, l)[:2], k[:2])
    compare("quarters sites", pp[2:6], k[2:6])
    print("Klasies oldest to youngest", [r[2:6] for r in (i, m, u)])
    early = total(l, a)[2:6]
    late = total(s, o)[2:6]
    compare("quarters earlier vs later", early, late)
    risks = []
    for move in product(range(3), repeat=4):
        if sum(move) != 2 or max(x - y for x, y in zip(move, s[2:6])) > 0:
            continue
        e = total(early, move)
        t = tuple(y - x for x, y in zip(move, late))
        risks.append(
            (e[2] / sum(e) - t[2] / sum(t), t[3] / sum(t) - e[3] / sum(e), exact(e, t))
        )
    print("possible allocations", len(risks))
    for label, v in zip(
        ("autumn earlier excess", "winter later excess", "exact"), zip(*risks)
    ):
        print(label, round(min(v), 6), round(max(v), 6))
    # Two synthetic calendars for the oldest Klasies layer.
    # Columns are quarters, rows are years. Visits in the same quarter
    # can leave multiple shells. No sampled years are known.
    resident = [i[2:6]] + [(0,) * 4] * 3
    rotating = [
        tuple(v if j == t else 0 for j, v in enumerate(i[2:6])) for t in range(4)
    ]
    assert total(*resident) == total(*rotating) == i[2:6]
    print(
        "years yielding all quarters",
        *[sum(all(r) for r in calendar) for calendar in (resident, rotating)],
    )


if __name__ == "__main__":
    run()

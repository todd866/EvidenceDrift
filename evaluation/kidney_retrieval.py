"""A fixed BM25 query panel over body paragraphs of PMC12270580."""

import re
import sys
from collections import Counter
from itertools import product
from math import log
from pathlib import Path

from defusedxml import ElementTree as ET


def terms(s):
    return re.findall(r"[a-z0-9]+", s.lower())


def queries():
    return [
        " ".join(q)
        for q in product(
            ("EMPA-KIDNEY", "empagliflozin", "EMPA-KIDNEY empagliflozin"),
            ("kidney", "renal"),
            (
                "risk reduction",
                "primary endpoint",
                "trial eligibility eGFR",
                "composite outcome",
            ),
        )
    ]


def rankings(paras, targets, b=0.75, radius=0):
    bags = [
        Counter(terms(" ".join(paras[max(i - radius, 0) : i + radius + 1])))
        for i in range(len(paras))
    ]
    lengths = [sum(c.values()) for c in bags]
    n = len(bags)
    mean = sum(lengths) / n
    df = Counter(t for c in bags for t in c)

    def match(ranks):
        a, h = [any(abs(i - j) <= radius for i in ranks) for j in targets]
        return "both" if a and h else "18" if a else "28" if h else "other"

    for q in queries():
        ids = sorted(set(terms(q)))

        def score(i, ids=ids):
            d = 1.2 * (1 - b + b * lengths[i] / mean)
            return sum(
                log(1 + (n - df[t] + 0.5) / (df[t] + 0.5))
                * 2.2
                * bags[i][t]
                / (bags[i][t] + d)
                for t in ids
                if bags[i][t]
            )

        ranked = sorted(range(n), key=score, reverse=True)
        yield q, ranked[:5], match(ranked[:1]), match(ranked[:5])


def panel(paras, targets, b=0.75, radius=0):
    for q, ranked, first, five in rankings(paras, targets, b, radius):
        yield q, ranked[0], first, five


def paper(raw):
    root = ET.fromstring(raw)
    if "10.4093/dmj.2025.0469" not in [
        x.text
        for x in root.findall("./front/article-meta/article-id")
        if x.get("pub-id-type") == "doi"
    ]:
        raise ValueError("different source")
    paras = [" ".join("".join(p.itertext()).split()) for p in root.findall("./body//p")]
    targets = []
    for rate, floor in [("18%", "25"), ("28%", "20")]:
        hits = [
            i
            for i, s in enumerate(paras)
            if "EMPA-KIDNEY" in s and rate in s and "eGFR " + floor in s
        ]
        if len(hits) != 1:
            raise ValueError("source changed")
        targets.append(hits[0])
    return paras, targets


def anchored(raw, pmid="36331190"):
    root = ET.fromstring(raw)
    ids = [
        ref.get("id")
        for ref in root.findall(".//ref")
        if any(x.text == pmid for x in ref.findall(".//pub-id[@pub-id-type='pmid']"))
    ]
    if len(ids) != 1 or not ids[0]:
        raise ValueError("ambiguous source reference")
    return [
        i
        for i, p in enumerate(root.findall("./body//p"))
        if any(ids[0] in (x.get("rid") or "").split() for x in p.findall(".//xref"))
    ]


def run(raw):
    paras, targets = paper(raw)
    print(len(paras), targets, anchored(raw))
    for b, r in [(0.75, 0), (0, 0), (1, 0), (0.75, 1)]:
        rows = list(panel(paras, targets, b, r))
        print(b, r, Counter(x[2] for x in rows), Counter(x[3] for x in rows))
        if (b, r) == (0.75, 0):
            for row in rows:
                print(*row)


if __name__ == "__main__":
    run(Path(sys.argv[1]).read_bytes())

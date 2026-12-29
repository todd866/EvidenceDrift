"""Can a printed p value locate one of several analyses of the same outcome?"""

import re
import sys
from collections import Counter
from decimal import Decimal
from itertools import combinations
from pathlib import Path

from .channel_primary import numeric
from .within_fetch import retrieve
from .within_pair import CUT, P, arms, digest, key


def tokens(s):
    for m in P.finditer(s):
        if not re.search("[<>≤≥]", m[0]):
            yield Decimal(re.search(r"[\d.]+(?:[eE][+-]?\d+)?", m[0])[0])


def choices(k, ms):
    for i, m in enumerate(ms):
        for (j, a), (l, b) in combinations(enumerate(m.get("analyses", [])), 2):
            if any(z.get("nonInferiorityType") != "SUPERIORITY" for z in (a, b)):
                continue
            if not arms(m, a) or arms(m, a) != arms(m, b):
                continue
            method = key(a.get("statisticalMethod", ""))
            if not method or method != key(b.get("statisticalMethod", "")):
                continue
            (op, x), (oq, y) = (numeric(z.get("pValue")) for z in (a, b))
            if op == oq == "=" and min(x, y) < CUT < max(x, y):
                yield digest(f"{k}/{i}/{j}/{l}"), min(x, y), max(x, y)


def screen(rows, abstracts):
    counts = Counter()
    for k, r in rows.items():
        opt = sorted(choices(k, r["measures"]))
        if not opt:
            continue
        counts["eligible"] += 1
        reports = [
            " ".join(abstracts[p]) for p in r["pmids"] if " ".join(abstracts[p]).strip()
        ]
        if not reports:
            continue
        _, x, y = opt[0]
        found = [v for s in reports for v in tokens(s)]
        counts["linked"] += 1
        counts["all", x in found, y in found] += 1
        if all(v.as_tuple().exponent <= -3 for v in (x, y)):
            precise = [v for v in found if v.as_tuple().exponent <= -3]
            counts["precise", x in precise, y in precise] += 1
        if x in found or y in found:
            print(k, x, y, x in found, y in found)
    return counts


if __name__ == "__main__":
    print(screen(*retrieve(Path(sys.argv[1]))))

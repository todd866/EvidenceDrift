"""Locate nearby percent changes and hazard ratios. Human-readable leads only."""

import gzip
import json
import re
import sys
from decimal import Decimal
from pathlib import Path

from defusedxml import ElementTree as ET
from evaluation.citation_paths import text

HR = re.compile(
    r"(?<!\w)(?:HR|hazard ratio)(?:\s*(?:of|was|=|:|,|is|–))?\s*(\d{1,2}[.,]\d{1,4})(?!\d)",
    re.IGNORECASE,
)
PCT = re.compile(r"(?<![\d.,])(\d{1,3}(?:[.,]\d{1,2})?)\s*%")
DOWN = re.compile(r"\b(?:reduc\w*|decreas\w*|lower\w*|less|declin\w*)\b", re.IGNORECASE)
UP = re.compile(r"\b(?:increas\w*|rais\w*|higher|more|greater|excess)\b", re.IGNORECASE)


def pairs(s):
    for m in HR.finditer(s):
        h = Decimal(m[1].replace(",", "."))
        left = s[max(0, m.start() - 170) : m.start()]
        left = re.split(r"[;!?]|\.\s+(?=[A-Z])", left)[-1]
        pp = [p for p in PCT.finditer(left) if p[1] not in {"95", "90", "99"}]
        if len(pp) != 1:
            continue
        p = pp[0]
        window = left[max(0, p.start() - 50) : p.end() + 34]
        lower = bool(DOWN.search(window))
        higher = bool(UP.search(window))
        if lower == higher:
            continue
        stated = Decimal(p[1].replace(",", "."))
        implied = (1 - h if lower else h - 1) * 100
        yield {
            "start": m.start(),
            "end": m.end(),
            "percent": str(stated),
            "hr": str(h),
            "direction": "lower" if lower else "higher",
            "gap": str(abs(stated - implied)),
            "window": s[max(0, m.start() - 175) : m.end() + 55],
        }


def corpus(folder):
    for f in sorted(folder.glob("*.xml.gz")):
        root = ET.fromstring(gzip.decompress(f.read_bytes()))
        for j, node in enumerate(root.findall("./body//p")):
            s = " ".join(text(node).split())
            for item in pairs(s):
                yield dict(pmid=f.name.split(".")[0], paragraph=j, **item)


def report(folder):
    rows = list(corpus(folder))
    flagged = [r for r in rows if Decimal(r["gap"]) >= 2]
    return {
        "papers": len({x["pmid"] for x in rows}),
        "pairs": len(rows),
        "equal": sum(Decimal(r["gap"]) == 0 for r in rows),
        "review": flagged,
    }


if __name__ == "__main__":
    print(
        json.dumps(report(Path(sys.argv[1]) / "reach" / "guidance"), ensure_ascii=False)
    )

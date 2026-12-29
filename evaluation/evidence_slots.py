"""Count explicit reference links by design category in a JATS evidence table."""

import re
import sys
from collections import Counter
from pathlib import Path

from defusedxml import ElementTree as ET

from .citation_paths import labels, text


def inventory(root, label):
    tables = [x for x in root.findall(".//table-wrap") if x.findtext("label") == label]
    if len(tables) != 1:
        raise ValueError("ambiguous table")
    refs = labels(root)
    rows = []
    for row in tables[0].findall(".//tr"):
        cells = row.findall("td")
        if not cells or len(cells) < 2 or not text(cells[1]):
            continue
        if len(cells) != 3 or not text(cells[1]).isdigit():
            raise ValueError("unrecognised row")
        category = None
        slots = []
        for x in cells[2].iter():
            if x.tag == "bold":
                category = text(x).rstrip(": ")
            if x.tag != "xref" or x.get("ref-type") != "bibr":
                continue
            rid = x.get("rid")
            if (
                not category
                or rid not in refs
                or refs[rid].findtext("label") != text(x)
            ):
                raise ValueError("unresolved citation")
            slots.append((category, rid))
        if len(slots) != int(text(cells[1])):
            raise ValueError("links do not reconcile")
        counts = Counter(rid for _, rid in slots)
        trials = [
            rid
            for c, rid in slots
            if re.fullmatch(r"Randomized Controlled Trials?", c, re.IGNORECASE)
        ]
        rows.append(
            {
                "topic": text(cells[0]),
                "entries": len(slots),
                "distinct": len(counts),
                "reused": {k: v for k, v in counts.items() if v > 1},
                "trials": trials,
                "slots": slots,
            }
        )
    if not rows:
        raise ValueError("empty table")
    return rows


if __name__ == "__main__":
    for r in inventory(ET.fromstring(Path(sys.argv[1]).read_bytes()), sys.argv[2]):
        print(r["topic"], r["entries"], r["distinct"], len(r["trials"]), r["reused"])

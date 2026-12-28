"""Audit displayed groups in two imaging tables. Repeated citations are not participant IDs."""

import hashlib
import re
from collections import Counter
from pathlib import Path

from defusedxml import ElementTree as ET

XML_SHA = "297bc67dd58d9f7cbc3e64353916c2d27d5421f6b04d0badf5e0ba270ae172e1"
ARTICLE = "https://pmc-oa-opendata.s3.amazonaws.com/PMC12421237.1/PMC12421237.1.xml"


def sample(cell):
    # Ref 86 explains the 49 as 17 plus 32. Only counts attached to = are groups.
    fields = re.sub(r"\(17 PD-F and 32 PD-NF\)", "", cell)
    if not all(
        re.fullmatch(r"[A-Za-z]+\s*=\s*[0-9]+", x.strip()) for x in fields.split(",")
    ):
        raise ValueError("unparsed sample cell")
    return tuple(map(int, re.findall(r"=\s*([0-9]+)", fields)))


def combine(tables):
    seen = {}
    appearances = Counter()
    for table in tables:
        for ref, patients in table.items():
            if seen.setdefault(ref, patients) != patients:
                raise ValueError("repeat with conflicting sizes")
            appearances[ref] += 1
    return {
        "rows": [len(t) for t in tables],
        "totals": [sum(sum(g) for g in t.values()) for t in tables],
        "references": len(seen),
        "one_per_reference": sum(sum(g) for g in seen.values()),
        "repeated": sorted(r for r, n in appearances.items() if n > 1),
    }


def read(data):
    if hashlib.sha256(data).hexdigest() != XML_SHA:
        raise ValueError("unexpected source edition")
    x = ET.fromstring(data)
    tables = []
    for code in ("fcaf315-T1", "fcaf315-T2"):
        table = {}
        for row in x.findall(f".//table-wrap[@id='{code}']//tbody/tr"):
            refs = [
                a.get("rid") for a in row[0].iter("xref") if a.get("ref-type") == "bibr"
            ]
            if len(refs) != 1 or not refs[0] or refs[0] in table:
                raise ValueError("ambiguous row")
            table[refs[0]] = sample(" ".join("".join(row[2].itertext()).split()))
        if not table:
            raise ValueError("table missing")
        tables.append(table)
    return combine(tables)


if __name__ == "__main__":
    import sys

    print(read(Path(sys.argv[1]).read_bytes()))

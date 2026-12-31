"""Published aggregates only. Compare a primary outcome partition to a later review."""

import gzip
import re
import sys
from pathlib import Path

from evaluation.citation_fetch import validate
from evaluation.citation_paths import labels, text
from evaluation.event_complement import contrast, reconcile


def article(folder, pmid, pmc, doi):
    raw = gzip.decompress((folder / f"{pmid}.xml.gz").read_bytes())
    return validate(raw, pmid, {"pmc": pmc, "doi": doi})


def one(seq):
    (value,) = seq
    return value


def primary(root):
    t = one(
        x
        for x in root.findall("./body//table-wrap")
        if text(x.find("label")) == "Table 4"
    )
    rows = [[text(c) for c in tr] for tr in t.findall(".//tr")]
    assert rows[0][1:3] == ["Survivors (n = 55)", "Non survivors (n = 100)"]
    row = one(r for r in rows if r[0].startswith("Co-infection"))
    assert row[1:] == ["1 (2%)", "5 (5%)", "0.424"]
    return 155, 100, 6, 5


def review(root):
    refs = labels(root)
    t = one(
        x for x in root.findall(".//table-wrap") if text(x.find("label")) == "Table 3"
    )
    found = {}
    for tr in t.findall(".//tr"):
        cells = [text(c) for c in tr]
        if len(cells) != 8 or not cells[2].startswith("COVID-19:"):
            continue
        ref = one(tr.findall(".//xref")).get("rid")
        k = int(re.search(r"\[(\d+)\]", cells[0])[1])
        if k == 44:
            assert "10.1371/journal.pone.0278175" in text(refs[ref])
            assert cells[5:] == ["8.8", "(1.001–77.26)", "0.030"]

        def pair(s):
            return tuple(map(int, re.match(r"COVID-19: (\d+)/(\d+)", s).groups()))

        (e, n), a, b = map(pair, cells[2:5])
        assert e == a[1] and n == a[1] + b[1] and k not in found
        found[k] = (a, b)
    assert set(found) == {43, 44, 47, 48, 49, 50}
    return found


def audit(folder):
    src = article(folder, "36454978", "PMC9714850", "10.1371/journal.pone.0278175")
    rev = article(folder, "40573442", "PMC12197689", "10.3390/v17060851")
    rows = review(rev)
    corrected, masks = reconcile(*primary(src), rows[44])
    assert masks == [(False, True)]
    for k, table in [*sorted(rows.items()), ("source44", corrected)]:
        ratio, ci, p = contrast(table)
        print(
            k,
            table,
            round(float(ratio), 4),
            [round(v, 4) for v in ci],
            round(float(p), 6),
        )
    for tables in [rows, dict(rows) | {44: corrected}]:
        print(
            "Fisher below .05",
            [k for k, v in tables.items() if contrast(v)[2] * 20 < 1],
        )


if __name__ == "__main__":
    audit(Path(sys.argv[1]))

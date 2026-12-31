"""Aggregate context and sensitivity checks. Inputs described in INLANDFISH.md."""
from collections import Counter
import hashlib
from itertools import product
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import warnings
import xml.etree.ElementTree as ET

import openpyxl
import pymupdf

INPUTS = {
    "fish.xml": ("https://www.frontiersin.org/journals/environmental-archaeology/articles/10.3389/fearc.2023.1201351/xml",
                 "d44a1bf11ae71bdcc430279cf4db9591f263ce61d57e4563e02f4185043b9b6e"),
    "fish.pdf": ("https://public-pages-files-2025.frontiersin.org/journals/environmental-archaeology/articles/10.3389/fearc.2023.1201351/pdf",
                 "34c74e7b9fcfe2c9d3fbfd18a92914af744e06f0255507bc7f7183034766b9fa"),
    "6.xlsx": ("https://pmc-oa-opendata.s3.amazonaws.com/PMC7190613.1/41467_2020_15969_MOESM6_ESM.xlsx",
               "2dd3c51ef7baa7fe25b674e97a4a44713e388debe8794c37069cc859d011df71"),
}


def retained(total, flagged, introduced):
    # Allocate each possible intersection of the two exclusion sets.
    return range(max(0, total-flagged-introduced), total-max(flagged, introduced)+1)


def rounding(total):
    return [k for k in range(total+1) if 1261*total <= 2000*k < 1263*total]


def contexts(book, squares):
    teeth = [r for r in book["Timor"].values if r[2] == "Matja Kuru 2"]
    assert len(teeth) == 4 and len({r[11] for r in teeth}) == 1
    high = max(t[9] for t in teeth)
    included = [t for t in teeth if t[4] in squares]
    assert all(15 <= int(t[5][len(t[4]):]) <= 46 for t in included)
    print("teeth by square", sorted(Counter(t[4] for t in teeth).items()))
    print("square overlap", len(included), "highest carbon in overlap",
          sum(t[9] == high for t in included))


def run(root):
    for name, (_, digest) in INPUTS.items():
        assert hashlib.sha256((root/name).read_bytes()).hexdigest() == digest
    xml = ET.parse(root/"fish.xml")
    text = lambda x: " ".join("".join(x.itertext()).split())
    body = text(xml.find(".//body"))
    assert "original Square D" in body and "five new squares, DD, C, B, BB and AA" in body
    squares = re.search("Fish remains from MK2 Square (B) and (DD) were analyzed", body).groups()
    with warnings.catch_warnings():
        warnings.filterwarnings("ignore", message="Unknown extension is not supported.*")
        book = openpyxl.load_workbook(root/"6.xlsx", read_only=True)
        contexts(book, squares)
        book.close()
    tables = [[[text(c) for c in r] for r in t.findall(".//tr")]
              for t in xml.findall(".//table-wrap")]
    tax, _, damage = tables
    with pymupdf.open(root/"fish.pdf") as doc:
        page = lambda i: " ".join(doc[i-1].get_text().split())
        for i, index in [(7, 13), (8, 35)]:
            assert " ".join(tax[index][7:]).strip() in page(i)
        assert "491, MNI = 14" in page(11) and "63.1%" in page(12)
    mk = {r[3] or r[1]: tuple(map(int, r[7:13:2])) for r in tax[3:13]}
    totals = tuple(map(int, tax[13][7:13:2]))
    assert tuple(map(sum, zip(*mk.values()))) == totals
    flags = [int(damage[k][9].split()[0]) for k in (4, 3, 2)]
    tilapia = mk["Cichlidae"]
    assert tax[5][5] == "Oreochromis mossambicus"
    assert all(t == int(damage[k][1]) for t, k in zip(totals, (4, 3, 2)))
    ranges = [retained(*r) for r in zip(totals, flags, tilapia)]
    print("MK2 total, modern appearance, tilapia, retained bounds")
    for n, f, u, r in zip(totals, flags, tilapia, ranges):
        print(n, f, u, min(r), max(r))
    later = [(b+c)/(a+b+c) for a,b,c in product(*ranges)]
    print("later two bins / all % raw min max", *(round(100*p, 3) for p in
          (sum(totals[1:])/sum(totals), min(later), max(later))))
    younger = [(k+c)/(a+b+c) for a,b,c in product(*ranges) for k in range(b+1)]
    print("post-11 ka retained % conditional on outer bins", round(100*min(younger), 3),
          round(100*max(younger), 3))
    marine = ["Scaridae", "Scombridae", "Serranidae", "Balistidae"]
    print("four family screen", *map(sum, zip(*(mk[key] for key in marine))))
    print("scombrids alone", *mk["Scombridae"])
    print("scombrids surviving both screens, middle minimum", max(0, mk["Scombridae"][1]-flags[1]))
    print("tilapia MNI sum of phases / total cell", sum(map(int, tax[5][8:14:2])), tax[5][14])
    print("fragmentary sum of phases / total cell",
          sum(int(r[3].split()[0]) for r in damage[2:5]), damage[5][3].split()[0])
    # Exclude nested species lines. Keep tentative family rows per printed totals.
    laili = [r for j, r in enumerate(tax) if 17 <= j <= 34 and j not in (18, 24, 30)]
    early, late, n = map(int, tax[35][7:13:2])
    assert [sum(int(r[col]) for r in laili) for col in (7,9,11)] == [early,late,n]
    assert [int(r[1]) for r in damage[8:11]] == [late,early,n]
    print("Laili counts and early %", early, late, n, round(100*early/n, 3))
    print("early numerators rounding to 63.1% for table / prose", rounding(n), rounding(491))
    print("largest early % if four added", round(100*(early+491-n)/491, 3))


if __name__ == "__main__":
    if len(sys.argv) > 1:
        run(Path(sys.argv[1]))
    else:
        with tempfile.TemporaryDirectory() as d:
            for name, (url, _) in INPUTS.items():
                subprocess.run(["curl", "-fsSL", "--retry", "3", "--max-time", "120",
                                url, "-o", str(Path(d)/name)], check=True)
            run(Path(d))

"""Aggregate isotope cross-check. Source files stay outside the repository."""
from collections import Counter, defaultdict
from itertools import combinations, product
from pathlib import Path
import hashlib
from decimal import Decimal
import xml.etree.ElementTree as ET
import zipfile
import subprocess
import sys
import tempfile
import warnings

import openpyxl

ROOT = "https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-020-15969-4/MediaObjects/"
SHA = {
    5: "e7e9a15e655863ed878d9d1bc00730e4926b6ed7b7c232cfeaad06aaeda65f3a",
    6: "2dd3c51ef7baa7fe25b674e97a4a44713e388debe8794c37069cc859d011df71",
    8: "690bce87f3183135ab6d85b22a1867082db9d0e64ffdc190bad39d09625e0714",
}
COAST, INLAND = "Asitau Kuru", "Matja Kuru 2"


def sheets(root, number):
    path = root/f"{number}.xlsx"
    assert hashlib.sha256(path.read_bytes()).hexdigest() == SHA[number]
    with warnings.catch_warnings():
        warnings.filterwarnings("ignore", message="Unknown extension is not supported.*")
        book = openpyxl.load_workbook(path, data_only=False)
    for name in (["Figure 2"] if number == 8 else ["Timor", "Alor"]):
        for row in list(book[name].values)[1:]:
            if number == 6:
                # The Alor plotting sheet uses the stratigraphic label.
                row = (row[int(name == "Alor")], *row[2:4], row[5], *row[7:], "Human")
            assert len(row) == 12 and all(isinstance(x, (int, float)) for x in row[6:8])
            yield (*row[:2], row[2].removesuffix("-Leste"), *row[3:])


def repeated(rows):
    groups = defaultdict(list)
    for i, row in enumerate(rows):
        groups[tuple(row[6:8])].append(i)
    return [v for v in groups.values() if len(v) > 1]


def allocation(rows):
    # Hold the single A row fixed, and keep the C site counts fixed.
    a, = [r for r in rows if r[10] == "A"]
    c = [r for r in rows if r[10] == "C"]
    assert Counter(r[1] for r in c) == {COAST: 4, INLAND: 4, "Matja Kuru 1": 4, "Lene Hara": 1}
    idx = set(range(len(c)))
    keys = [tuple(r[6:8]) for r in c]
    total = hit = 0
    for inland in combinations(idx, 4):
        target = {keys[i] for i in inland}
        for coast in combinations(idx.difference(inland), 4):
            candidate = {keys[i] for i in coast} | {tuple(a[6:8])}
            hit += len(target & candidate) == 4
            total += 1
    return hit, total


def raw_pairs(path, sheet, site_col, isotope_cols):
    # Re-read the stored numbers without Excel display formatting or floats.
    with zipfile.ZipFile(path) as book:
        strings = ["".join(el.itertext()) for el in ET.fromstring(book.read("xl/sharedStrings.xml"))]
        xml = ET.fromstring(book.read(f"xl/worksheets/sheet{sheet}.xml"))
    found = defaultdict(Counter)
    for row in xml.findall(".//{*}sheetData/{*}row"):
        cells = {c.attrib["r"].rstrip("0123456789"): c for c in row.findall("{*}c")}
        if site_col not in cells or cells[site_col].get("t") != "s":
            continue
        site = strings[int(cells[site_col].findtext("{*}v"))]
        if site not in (COAST, INLAND):
            continue
        if site_col == "B" and strings[int(cells["L"].findtext("{*}v"))] != "Human":
            continue
        assert all(cells[k].find("{*}f") is None for k in isotope_cols)
        found[site][tuple(Decimal(cells[k].findtext("{*}v")) for k in isotope_cols)] += 1
    return found


def run(root):
    raw = raw_pairs(root/"6.xlsx", 2, "C", "JK")
    assert raw == raw_pairs(root/"8.xlsx", 1, "B", "GH")
    print("XML shared exact pairs", len(raw[INLAND] & raw[COAST]))
    data = list(sheets(root, 5))+list(sheets(root, 6))
    assert Counter(data) == Counter(sheets(root, 8))
    print("full matched rows", len(data))
    for kind in ("Marine", "Terrestrial", "Human"):
        subset = [r for r in data if r[-1] == kind]
        dup = repeated(subset)
        assert all(len(pair) == 2 for pair in dup)
        print(kind, len(subset), "repeated pairs", len(dup), "across sites",
              sum(subset[i][1] != subset[j][1] for i, j in dup))
    human = [r for r in data if r[-1] == "Human"]
    early, = [r for r in human if r[10] == "A"]
    assert early[1] == COAST
    pairs = repeated(human)
    assert all({human[i][1], human[j][1]} == {COAST, INLAND} for i, j in pairs)
    print("tooth description differs", sum(human[i][5] != human[j][5] for i, j in pairs))
    print("human cross-site phases", sorted(tuple(sorted([human[i][10], human[j][10]]))
                                             for i, j in pairs))
    print("phase C site allocations, exact match / total", *allocation(
        [r for r in human if r[2] == "Timor"]))
    for site, kind in [(COAST, "Terrestrial"), (COAST, "Marine"), ("Makpan", "Terrestrial")]:
        group = [r for r in data if r[1] == site and r[10] == "A" and r[-1] == kind]
        carbon = [r[6] for r in group]
        print(site, kind, group[0][8], len(group), min(carbon), max(carbon),
              "at or above early tooth", sum(x >= early[6] for x in carbon))
        if site == COAST and kind == "Terrestrial":
            print("carbon gap above local terrestrial maximum", round(early[6]-max(carbon), 2))
    print("other Asitau human rows", sum(r[1] == COAST and r[10] != "A" for r in human))
    print("all Asitau later carbon maximum", max(r[6] for r in human if r[1] == COAST and r[10] != "A"))
    marked = set(i for pair in pairs for i in pair)
    results = Counter()
    for keep in product(*pairs):
        left = [r for i, r in enumerate(human) if i not in marked or i in keep]
        results[(sum(r[10] == "A" for r in left), sum(r[1] == INLAND and r[6] == early[6] for r in left))] += 1
    print("one per pair: (early retained, matching inland retained) counts", sorted(results.items()))
    left = [r for i, r in enumerate(human) if i not in marked]
    print("both sides withheld: human total, early, inland", len(left),
          sum(r[10] == "A" for r in left), sum(r[1] == INLAND for r in left))


if __name__ == "__main__":
    if len(sys.argv) > 1:
        run(Path(sys.argv[1]))
    else:
        with tempfile.TemporaryDirectory() as d:
            for n in SHA:
                url = ROOT + f"41467_2020_15969_MOESM{n}_ESM.xlsx"
                subprocess.run(["curl", "-fsSL", "--retry", "3", "--max-time", "120",
                                url, "-o", str(Path(d)/f"{n}.xlsx")], check=True)
            run(Path(d))

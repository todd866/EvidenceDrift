"""Farasan archaeological chronology. Published ranges used as sensitivity bounds."""

from hashlib import sha256
from pathlib import Path
from xml.etree import ElementTree as ET
import openpyxl
import re
import sys
import zipfile

PINS = {
    "far.xml": "49c02fac93efca307dae7b053478313614e46f06c2a7327fa8ac983b4f44c0cc",
    "s001.xlsx": "03826629e22fb21878b341aff6a945f64a9cad0366065639f2c542dbba639213",
    "s002.docx": "f2c609f3e98e9bde3df14fa05c6857b39ae9b7ae9d5aa0e8b965d5149a8ffc32",
}
HEARTH = "28618"


def read(root):
    for k, v in PINS.items():
        assert sha256((root / k).read_bytes()).hexdigest() == v
    table = ET.parse(root / "far.xml").findall(".//table-wrap")[0]
    article = {}
    for tr in table.findall(".//tr"):
        r = ["".join(c.itertext()).strip() for c in tr]
        if r[1].startswith("OxA-"):
            if r[0]:
                site = r[0]
            article[r[1][4:]] = (site, int(r[2]), int(r[3]), int(r[6]), int(r[5]))
    book = openpyxl.load_workbook(root / "s001.xlsx", read_only=True, data_only=True)
    records = {}
    for i, r in enumerate(book.active.values, 1):
        if not str(r[1]).startswith("OxA-"):
            continue
        if r[0]:
            site = r[0]
        code = r[1][4:]
        assert code not in records
        records[code] = (site, r[2], r[3], r[6], r[5])
        assert (code not in article) == str(r[9]).startswith("below base")
        if code not in article:
            print("below", i, site, code, r[6], r[5], r[8])
    book.close()
    assert len(article) == 55 and len(records) == 62
    assert all(records[k] == v for k, v in article.items())
    with zipfile.ZipFile(root / "s002.docx") as z:
        txt = "".join(ET.fromstring(z.read("word/document.xml")).itertext())
    entries = re.findall(r'R_Date\("([^"]+)",\s*(\d+),\s*(\d+)\)', txt)
    assert len(entries) == txt.count("R_Date")
    errors = {}
    for name, age, sd in entries:
        k = re.sub("[^0-9]", "", name)
        assert int(age) == records[k][1]
        errors.setdefault(k, set()).add(int(sd))
    assert set(errors) == set(article)
    print(
        "workbook, table, model entries, distinct model IDs",
        len(records),
        len(article),
        len(entries),
        len(errors),
    )
    for k in sorted(errors):
        if errors[k] != {records[k][2]}:
            print("uncertainty", k, records[k][0], records[k][2], sorted(errors[k]))
    return records, article


def oldest(rows):
    return max(a for a, b in rows), max(b for a, b in rows)


def difference(first, second):
    a, b = first
    x, y = second
    return a - y, b - x


def compare(rows, drop=None):
    post = {"JW1705", "JW3120", "JE5641", "JE5642", "JW1864"}
    near, far = [
        oldest(
            [r[3:] for r in rows.values() if (r[0] in post) == side and r[0] != drop]
        )
        for side in (False, True)
    ]
    return far, near, difference(far, near)


def run(root):
    records, article = read(root)
    with_hearth = {**article, HEARTH: records[HEARTH]}
    for name, rows in [
        ("table", article),
        ("hearth", with_hearth),
        ("all context stress test", records),
    ]:
        print(name, "set back, shore, age lead", *compare(rows))
        out = {s: compare(rows, s)[2] for s in sorted({v[0] for v in rows.values()})}
        print(
            "single omissions changing bounds",
            [(s, pair) for s, pair in out.items() if pair != compare(rows)[2]],
        )
    for site in ("JW1705", "JW3120", "JE0087", "JE5656"):
        dates = sorted([v[3:] for v in article.values() if v[0] == site], reverse=True)
        print(site, "two oldest", dates[:2], "difference", difference(*dates[:2]))
    early = records[HEARTH][3:]
    for key in ["31167", "28616", "28413", "31454"]:
        print("date minus buried shell", key, difference(records[key][3:], early))
    for age in [6000, 6200, 6400, 6600, 6800, 7000]:
        print(
            "older than",
            age,
            "sites wholly, possibly",
            *[len({r[0] for r in with_hearth.values() if r[i] > age}) for i in [3, 4]],
        )


if __name__ == "__main__":
    run(Path(sys.argv[1]))

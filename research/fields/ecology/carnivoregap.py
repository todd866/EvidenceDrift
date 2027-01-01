"""Audit age support in Faurby et al. Table S2. Ages in hundredths of Ma."""
from collections import Counter, defaultdict
from decimal import Decimal
import hashlib
import io
import os
from pathlib import Path
import subprocess
from xml.etree import ElementTree
from zipfile import ZipFile

SOURCES = [
    ("https://pmc-oa-opendata.s3.amazonaws.com/PMC7079157.1/ELE-23-537-s001.docx",
     "0de43f95245f9214fa963281b13fe5f6e9720b80495446711fec433448bfb5f8"),
    ("https://zenodo.org/records/3521578/files/Supplementary%20tables.docx",
     "9dfcf18c1c2c609f1e2016b95de339ac4dadfef0f4e36f4da03139fb11068239"),
]


def table(url, digest):
    archive = os.getenv("S2_ZENODO") if "zenodo.org" in url else None
    data = Path(archive).read_bytes() if archive else subprocess.check_output(
        ["curl", "-fsSL", "--retry", "4", "--max-time", "90", url])
    if hashlib.sha256(data).hexdigest() != digest:
        raise ValueError(url)
    root = ElementTree.fromstring(ZipFile(io.BytesIO(data)).read("word/document.xml"))
    return [["".join(x.text or "" for x in cell.findall(".//{*}t"))
             for cell in row.findall("{*}tc")]
            for row in root.findall(".//{*}tbl")[1].findall("{*}tr")]


def age(s):
    n = Decimal(s) * 100
    assert n == int(n)
    return int(n)


def gap(spans):
    """Longest open interval inside the record missed by every age interval."""
    ordered = sorted(spans)
    right = ordered[0][1]
    widest = 0
    for low, high in ordered[1:]:
        widest = max(widest, low - right)
        right = max(right, high)
    return widest


def coverage(spans, low, high):
    forced = any(low <= a and b <= high for a, b in spans)
    possible = any(a <= high and low <= b for a, b in spans)
    bracket = any(b < low for a, b in spans) and any(a > high for a, b in spans)
    crosses = min(b for a, b in spans) <= high and max(a for a, b in spans) >= low
    return forced, possible, bracket and not possible, crosses


def key(s):
    return "".join(c for c in s.lower() if c.isalnum())


def main():
    rows, archive = [table(*source) for source in SOURCES]
    assert rows == archive
    checklist = Counter(key(x[1]) for x in rows[3:92])
    records = rows[94:]
    names = {key(x[1]) for x in records}
    print("S2 identical cell text across archives. Checklist rows, unique, occurrence rows, unique")
    print(sum(checklist.values()), len(checklist), len(records), len(names))
    print("Repeated checklist keys", sorted(k for k in checklist if checklist[k] > 1))
    print("Occurrence only", sorted(names - checklist.keys()), "Checklist only", sorted(checklist.keys() - names))
    groups = defaultdict(list)
    metadata = {}
    for _, label, status, old, young, water, size in records:
        name = key(label)
        assert metadata.setdefault(name, (status, water, size)) == (status, water, size)
        assert age(young) <= age(old)
        groups[name].append((age(young), age(old)))
    for size in ("Large", "Small"):
        land = {k: v for k, v in groups.items() if metadata[k][1:] == ("No", size)}
        print(size, "terrestrial labels, repeated, gaps >=0.25, >=0.50, >=0.75 Ma")
        print(len(land), sum(len(v) > 1 for v in land.values()),
              *[sum(gap(v) >= t for v in land.values()) for t in (25, 50, 75)])
        print("Ma forced possible silent-bracketed range-through")
        for low in range(100, 301, 25):
            print(f"{low/100:.2f}-{(low+25)/100:.2f}",
                  *map(sum, zip(*(coverage(v, low, low+25) for v in land.values()))))
        print("status n forced<=2 possible<=2 no possible record at or younger than 1.50")
        for status in ("Extinct", "Extant"):
            vs = [v for k, v in land.items() if metadata[k][0] == status]
            print(status, len(vs), sum(min(b for a, b in v) <= 200 for v in vs),
                  sum(min(a for a, b in v) <= 200 for v in vs),
                  sum(min(a for a, b in v) > 150 for v in vs))


if __name__ == "__main__":
    main()

"""Aggregate checks of the archived supplements, source series and Fig 2."""

import csv, gzip, hashlib, re, zipfile
from pathlib import Path
from urllib.request import urlopen
from xml.etree import ElementTree as ET
import numpy as np
import openpyxl, pymupdf
from scipy.stats import CensoredData, logrank


def fetch(name, url, digest):
    p = Path(name)
    if not p.exists():
        with urlopen(url, timeout=120) as response:
            raw = response.read()
        assert hashlib.sha256(raw).hexdigest() == digest
        p.write_bytes(raw)
    assert hashlib.sha256(p.read_bytes()).hexdigest() == digest
    return p


base = "https://pmc-oa-opendata.s3.amazonaws.com/PMC9705306.1/"
supp = base + "41598_2022_25059_MOESM"
leg = fetch(
    "legends.docx",
    supp + "1_ESM.docx",
    "bcd992437fb335c83be8f7b75cfefff020e6e9fb2629eaec733995113084ec32",
)
with zipfile.ZipFile(leg) as z:
    text = "".join(ET.fromstring(z.read("word/document.xml")).itertext())
    assert re.search(
        "table 6.*?GSE25065.*?table 7.*?GSE21653", " ".join(text.split()), re.I
    )


def table(j, digest):
    p = fetch(f"il{j}.xlsx", supp + str(j) + "_ESM.xlsx", digest)
    w = openpyxl.load_workbook(p, read_only=True, data_only=True)
    assert len(w.worksheets) == 1
    rows = list(w.active.values)
    assert rows[0][1:] == ("time", "status", "risk score", "group")
    return rows[1:]


a = table(11, "1293102e5f3690e2ea20d3012c0685bf64290a688ae3fe34a5e99c88a363180e")
b = table(12, "385840ecc720334baef5e0b9d1462c900d1ab1ff944aa5961fbb5fa8fa82db19")
assert len(a) == len(b) == len(set(x[0] for x in a)) == 248
assert all((x[0], x[2], x[4]) == (y[0], y[2], y[4]) for x, y in zip(a, b))
for j, tol in [(1, 4e-9), (3, 5e-10)]:
    delta = max(abs(x[j] - y[j]) for x, y in zip(a, b))
    assert delta < tol
    print("column", j + 1, "maximum absolute difference", delta)


def geo(i, digest):
    url = f"https://ftp.ncbi.nlm.nih.gov/geo/series/GSE{i[:2]}nnn/GSE{i}/matrix/GSE{i}_series_matrix.txt.gz"
    path = fetch("gse" + ("65" if i == "25065" else i) + ".gz", url, digest)
    with gzip.open(path, "rt") as f:
        for row in csv.reader(f, delimiter="\t"):
            if not row:
                continue
            if row[0] == "!Sample_geo_accession":
                data = {s: {} for s in row[1:]}
                assert len(data) == len(row) - 1
            if row[0] == "!Sample_characteristics_ch1":
                for d, s in zip(data.values(), row[1:], strict=True):
                    k, _, v = s.partition(":")
                    d[k] = v.strip()
            if row[0] == "!series_matrix_table_begin":
                break
    return data


g = geo("25065", "adac6710a8452be19e0f73070668b186a282ebeb34f9aaec09c884906034f6e9")
h = geo("21653", "f13e3bf972bd92a6fd53a1fbe42ad7c84caf4651df3a5e836f70dd3b22b5e76f")
assert len(g) == 198 and len(h) == 266
assert all(
    key in h
    and key not in g
    and float(h[key]["dfs evt"]) == status
    and abs(float(h[key]["dfs time (months)"]) / 12 - time) < 1e-10
    for key, time, status, score, group in b
)
print("both tables matched to GSE21653 DFS", len(b))
groups = []
for group in ["high", "low"]:
    rows = [v for v in b if v[4] == group]
    groups.append(
        CensoredData.right_censored([v[1] for v in rows], [v[2] == 0 for v in rows])
    )
    risk_c = [sum(v[1] >= day for v in rows) for day in range(0, 21, 5)]
    assert risk_c == {"high": [131, 44, 9, 1, 0], "low": [117, 61, 13, 1, 0]}[group]
    print("Fig 2C", group, risk_c)
assert logrank(*groups).pvalue < 0.0001
print("Fig 2C logrank", logrank(*groups).pvalue)

times = np.array([float(d["drfs_even_time_years"]) for d in g.values()])
events = np.array([int(d["drfs_1_event_0_censored"]) for d in g.values()])
risk = [int(sum(times >= y)) for y in range(0, 9, 2)]
assert risk == [129 + 69, 93 + 55, 39 + 29, 3 + 3, 0]
print("Fig 2B pooled risk counts", risk)
pdf = fetch(
    "il.pdf",
    base + "PMC9705306.1.pdf",
    "c547f5720132e8b14125a174fc1feda277645cb83dcf072500743e255cc9c7d9",
)
draw = pymupdf.open(pdf)[5].get_drawings()
# The time axis runs up the page. Select paths by geometry.
curves = [
    d
    for d in draw
    if 81.50 < d["rect"].x0 < 81.53
    and 508.92 < d["rect"].y1 < 508.95
    and len(d["items"]) > 50
]
assert len(curves) == 2
origin = curves[0]["items"][0][1].y
assert abs(origin - curves[1]["items"][0][1].y) < 1e-4
ticks = sorted(
    [
        a.y
        for d in draw
        for kind, a, c in (v for v in d["items"] if v[0] == "l")
        if 147.24 < a.x < 147.26 and abs(c.y - a.y) < 0.001 and 358 < a.y < 509
    ],
    reverse=True,
)
assert len(ticks) == 5
scale = (ticks[0] - ticks[-1]) / 8
drops = sorted(
    [
        (origin - a.y) / scale
        for d in curves
        for kind, a, c in d["items"]
        if a.x < c.x and abs(a.y - c.y) < 0.001
    ]
)
assert len(drops) == sum(events) == 45
delta = np.abs(np.sort(times[events == 1]) - drops) * 365.25
print(
    "Fig 2B origin offset in points, days",
    origin - ticks[0],
    (origin - ticks[0]) * 365.25 / scale,
)
print("Fig 2B number of steps, maximum discrepancy in days", len(drops), max(delta))
assert max(delta) < 0.1

"""Recheck published workbooks in memory. Python standard library."""
from collections import Counter, defaultdict
from hashlib import sha256
from io import BytesIO
from urllib.request import urlopen
from xml.etree import ElementTree as ET
from zipfile import ZipFile

BASE = "https://pmc-oa-opendata.s3.amazonaws.com/PMC10033418.1/"
HASH = {7: "4d7aa8721129b829f956109e9219c560e120a2d295f8915e4a456b6b71f1562a",
        8: "af617f13095804cfdd171cc02b21ceb191b42d134e3f42843fee17de9c86a379"}


def read(n):
    data = urlopen(BASE + f"41586_2023_5793_MOESM{15+n}_ESM.xlsx", timeout=30).read()
    if sha256(data).hexdigest() != HASH[n]:
        raise ValueError("Source changed")
    with ZipFile(BytesIO(data)) as z:
        def xml(p):
            return ET.fromstring(z.read("xl/" + p + ".xml"))
        strings = ["".join(x.itertext()) for x in xml("sharedStrings")]
        for i, sheet in enumerate(xml("workbook").find("{*}sheets"), 1):
            cols = defaultdict(dict)
            for cell in xml(f"worksheets/sheet{i}").iterfind(".//{*}c"):
                value = cell.findtext("{*}v")
                if not value:
                    continue
                key = cell.get("r")
                col = key.rstrip("0123456789")
                row = int(key[len(col):])
                if col in "ABCD" and row >= 5 and cell.get("t") != "s":
                    cols[col][row] = float(value)
                if key in ("A1", "A2", "B3", "D4") and cell.get("t") == "s":
                    print(sheet.get("name"), key, strings[int(value)])
            yield cols


b, c, e, f, g = read(7)
h, i = read(8)
for col in "ABCD":
    x, y = f[col], g[col]
    print(col, len(x), len(y), sum(x.get(j) == v for j, v in y.items()),
          sum((Counter(x.values()) & Counter(y.values())).values()))
assert all(f["A"][r] == g["A"][r] for r in range(5, 159))

for name, mouse, human, tol, factors in [
    ("circularity", b, e, 1.1e-8, [.96352, .952144, 1.0027149, .959883]),
    ("distance", h, i, 1.1e-7, [1.092765, 1.103552, 1.029985]),
]:
    seen_x, seen_y = set(), set()
    for q in factors:
        for a in "AB":
            for k in "ABCD":
                pairs = sorted((r, s) for r, x in mouse[a].items()
                               for s, y in human[k].items() if abs(x - q*y) < tol)
                if pairs:
                    print(name, q, a, k, len(pairs), pairs[0], pairs[-1],
                          [p for p, prev in zip(pairs[1:], pairs)
                           if p != (prev[0]+1, prev[1]+1)])
                if (a, k) == ("B", "D"):
                    for r, s in pairs:
                        assert r not in seen_x and s not in seen_y
                        seen_x.add(r)
                        seen_y.add(s)
    print(name, len(seen_x), "unique pairs")

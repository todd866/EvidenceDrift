"""Read Table S4 straight from the authors' supplement. No individual records."""
from itertools import product
import subprocess
import io
import hashlib
import zipfile
import xml.etree.ElementTree as ET

data = subprocess.check_output(["curl", "-fsSL", "--max-time", "30", "https://links.lww.com/JCP/A773"])
assert hashlib.sha256(data).hexdigest() == "8a162f7d3772ab2c887e1cfcec98fdf8267dea0949c8174431dd07fc1967acfa"
doc=ET.fromstring(zipfile.ZipFile(io.BytesIO(data)).read("word/document.xml"))
ns="{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
def cells(row):
    return ["".join(t.text or "" for t in c.iter(ns+"t")) for c in row.findall(ns+"tc")]
tables=[[cells(row) for row in table.findall(ns+"tr")] for table in doc.iter(ns+"tbl")]

assert "NCT00824291" in tables[0][6][0]
assert tables[0][-1][1:] == ["5164", "1727", "883", "847", "1707"]
assert 5164 - 847 == 4317 == 1727 + 883 + 1707
s4 = tables[3]
rows = []
for arm, block, idx in [("placebo", s4[4:8], [1,3,5,7]), ("drug", s4[11:16], [1,4,7])]:
    assert block[-1][0] == "Total"
    counts = [[int(row[j]) for j in idx] for row in block]
    assert all(sum(row[:-1]) == row[-1] for row in counts)
    assert [sum(c) for c in zip(*counts[:-1])] == counts[-1]
    for labels, (yes,*no,total) in zip(block[:-1], counts[:-1]):
        print(arm, labels[0], yes, sum(no), total)
        rows.append((yes,sum(no)))
assert rows == [(187,63),(190,231),(67,478),(186,33),(557,110),(248,262),(59,243)]
# Each bit is a prediction indexed by (arm, symptom trajectory).
def audit(group):
    n = sum(a+b for a,b in group)
    costs = [(sum(cell[bit] for cell, bit in zip(group, rule)), rule)
             for rule in product((0,1), repeat=len(group))]
    errors, best = min(costs)
    assert errors == sum(min(cell) for cell in group)
    print(n, errors, round(100*errors/n, 2), best)
    return n, errors
assert audit(rows[:3]) == (1216,320)
assert audit(rows[3:]) == (1698,450)
assert audit(rows) == (2914,770)
assert audit([rows[i] for i in (0,2,3,6)]) == (1316,222)
assert audit([rows[i] for i in (1,4,5)]) == (1598,548)
assert audit([rows[i] for i in (1,5)]) == (931,438)

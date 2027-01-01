"""Check the denominator trail from archived JATS and manually read Figure 1."""

from hashlib import sha256
from pathlib import Path
from urllib.request import urlopen
import xml.etree.ElementTree as ET
from itertools import product
from scipy.stats import fisher_exact


def read(pmc, digest):
    name = f"PMC{pmc}.1.xml"
    p = Path(name)
    b = (
        p.read_bytes()
        if p.exists()
        else urlopen(
            f"https://pmc-oa-opendata.s3.amazonaws.com/PMC{pmc}.1/{name}", timeout=45
        ).read()
    )
    if sha256(b).hexdigest() != digest:
        raise ValueError(name)
    return ET.fromstring(b)


def text(x):
    return " ".join("".join(x.itertext()).split())


def rows(a):
    return [[text(c) for c in r] for r in a.iter("tr") if "El-Hamamsy" in text(r)]


trial = read(
    7838650, "60dfb75a2353beb3e0b14c387cedbc4f725124071f09d35eafffe5b85cd9bfa0"
)
old = read(7661422, "1c8247e5b9229ca7eadf52d68d1c49996ad41a92c4243f9d693764c57f4f9cee")
new = read(12570484, "ec0ebd4224820c7759a5cb05b570250ff9434751ef859258a2a61fc7568f0080")
assert "clinical deterioration" in text(trial) and "25 patients" in text(trial)
t = list(trial.iter("table-wrap"))[1]
print(text(t)[:220])
assert all(v in text(t) for v in ["9 (60)", "11 (78.6)", "3 (21.4)", "6 (40)"])
a = rows(old)
b = rows(new)
assert a[0][3] == "50" and a[-1][-3:] == ["78.6%b", "60%b", "0.427"]
assert b[0][4:7] == ["30", "15", "15"]
assert [r[3:5] for r in b[1:]] == [
    ["15 vs. 15", "3.4 vs. 3"],
    ["15 vs. 15", "1.6 vs. 1.47"],
]
print("review counts", a[0][3], b[0][4:7], b[1][3], b[2][3])
# Columns in the flow diagram are transcribed in treatment, control order.
for deaths, missed, no_scan, yes, no in [
    ((4, 5), (0, 1), 1, 11, 3),
    ((5, 2), (1, 2), 0, 9, 6),
]:
    visit = 25 - sum(deaths) - sum(missed)
    assert visit == 15 and visit - no_scan == yes + no
    print(
        "death, missed, visit, scanned",
        sum(deaths),
        sum(missed),
        visit,
        visit - no_scan,
    )
for n, m in [(14, 15), (25, 25)]:
    print(
        "documented",
        n,
        m,
        100 * (11 / n - 9 / m),
        fisher_exact([[11, n - 11], [9, m - 9]]).pvalue,
    )
outcomes = {4 * (11 + x - 9 - y) for x, y in product(range(3), range(4))}
assert outcomes == set(range(-4, 17, 4))
print("compatible percentage points", sorted(outcomes))

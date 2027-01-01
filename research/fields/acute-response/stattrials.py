"""Compare published aggregate survival estimates. Run alongside statpool.py."""

import re
from pathlib import Path
from hashlib import sha256
from urllib.request import urlopen
import xml.etree.ElementTree as ET
import numpy as np
from scipy.stats import norm
from statpool import pool, rows


def source(local, pmc, name, digest):
    p = Path(local)
    data = (
        p.read_bytes()
        if p.exists()
        else urlopen(
            f"https://pmc-oa-opendata.s3.amazonaws.com/PMC{pmc}.1/{name}", timeout=60
        ).read()
    )
    if sha256(data).hexdigest() != digest:
        raise ValueError(name)
    if name.endswith(".xml"):
        return ET.fromstring(data)


a = source(
    "strct.xml",
    6301687,
    "PMC6301687.1.xml",
    "f63a8014c6586b58ede32ae71ceb587dda485ed7839c1183819bac6391a6a0fa",
)
source(
    "rct10.jpg",
    6301687,
    "pone.0209486.g002.jpg",
    "cd68d8b347bc3f355ddc7996b107426eff74f6e14c6b7bb8505afff5f62a9ea1",
)
h = source(
    "hus.xml",
    3168480,
    "PMC3168480.1.xml",
    "42c015fe9abfd549c270d062e72d54b5d9ed0b641a7a18a97197c204926f359b",
)
l = source(
    "lee17.xml",
    5654166,
    "PMC5654166.1.xml",
    "dd335e53a63132ea067956c6121e90c7d18fe67aafed3ab247d5992cef2f4713",
)


def content(x):
    return " ".join("".join(x.itertext()).split())


tab = [[content(c) for c in r] for r in a.find(".//table").iter("tr")][1:]
names = [r[0].split()[0] for r in tab]
n = np.array([sum(map(int, r[9].split("/"))) for r in tab])
recon = np.array([16 <= int(re.search(r"\[(\d+)\]", r[0])[1]) <= 21 for r in tab])
shared = [names.index(k) for k in ["Han", "Kim", "Lee"]]
print(names, n, n.sum(), n[shared].sum(), n[recon].sum())
assert n.sum() == 1901 and "1,881" in content(a) and not recon[shared].any()
assert tab[names.index("Hus")][9:10] + tab[names.index("Hus")][13:15] == [
    "49/42",
    "49",
    "39.5",
]
assert all(
    t in content(h) for t in ["31 TDL and 38 TD", "49 versus 39.5", "47.5 versus 36.5"]
)
print("Transplant proportions", 18 / 49, 4 / 42)
table = np.array([list(map(float, re.findall(r"\d+\.\d+", r[11]))) for r in tab])
# Figure 2 point estimates read manually. Keep Table 1 precision on log scale
# by reversing both bounds for the two reciprocal rows (figure labels clipped).
plot = table.copy()
for k, v in [("Lee", 1.03), ("El-Hamamsy", 1.05)]:
    i = names.index(k)
    plot[i] = [v, 1 / table[i, 2], 1 / table[i, 1]]
assert np.allclose(plot[shared, 0], rows[:3, 0])
assert "HR for death was 1.03" in content(l)
for label, sample in [
    ("2023 shared", rows[:3]),
    ("2018 table", table),
    ("2018 figure approximation", plot),
    ("without Hus", plot[np.array(names) != "Hus"]),
    ("four outside KM reconstruction", plot[~recon]),
    ("six reconstructed", plot[recon]),
]:
    _, _, ci, weights, i2 = pool(sample, True)
    print(label, ci.round(4), round(max(0, i2), 4))
for hr, lo, hi in [(1.03, 0.58, 1.80), (1.38, 0.84, 2.29)]:
    print(
        "Lee approximate two-sided Wald p",
        hr,
        2 * norm.sf(abs(np.log(hr)) * 3.92 / np.log(hi / lo)),
    )

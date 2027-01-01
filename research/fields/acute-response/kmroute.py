"""Check published aggregates only. Python with PyMuPDF and NumPy."""

import xml.etree.ElementTree as ET
from fractions import Fraction as F
from hashlib import sha256
from itertools import combinations
from math import exp, prod, sqrt
from statistics import NormalDist
from urllib.request import urlopen
from pathlib import Path
import numpy as np
import pymupdf as pdf


def source(id, name, digest, local=None):
    p = Path(local or name)
    b = (
        p.read_bytes()
        if p.exists()
        else urlopen(
            f"https://pmc-oa-opendata.s3.amazonaws.com/PMC{id}.1/{name}", timeout=45
        ).read()
    )
    if sha256(b).hexdigest() != digest:
        raise ValueError(name)
    return b


def content(x):
    return " ".join("".join(x.itertext()).split())


trial = ET.fromstring(
    source(
        7838650,
        "PMC7838650.1.xml",
        "60dfb75a2353beb3e0b14c387cedbc4f725124071f09d35eafffe5b85cd9bfa0",
    )
)
assert len(trial.findall(".//fig")) == 1 and "flow diagram" in content(
    trial.find(".//fig")
)
assert all(
    t in content(trial)
    for t in (
        "17.7%",
        "8% (median OS",
        "25 patients",
        "death from any cause, or being lost",
        "0.392",
        "0.880",
    )
)
doc = pdf.open(
    stream=source(
        7838650,
        "PMC7838650.1.pdf",
        "37946f5968345dfd618fc0789c178c9d17b12bfa3b4be734046729905d59d014",
        "PMC7838650.pdf",
    ),
    filetype="pdf",
)
print("PDF raster image counts", [len(p.get_images()) for p in doc])
review = ET.fromstring(
    source(
        6301687,
        "PMC6301687.1.xml",
        "f63a8014c6586b58ede32ae71ceb587dda485ed7839c1183819bac6391a6a0fa",
        "strct.xml",
    )
)
assert "digitizing the published KM curves" in content(review)
for r in review.find(".//table").iter("tr"):
    if content(r).startswith(("El-Hamamsy", "Lim", "Hus")):
        print([content(c) for c in r][9:])


# Serialise tied events before censoring. Start with every exit an event.
# A censor at risk set i removes the factor (i-1)/i from that product.
def minimum(rate, left):
    for c in range(5):
        for k in range(1, left + 1):
            for z in combinations(range(k + 1, 26), c):
                s = F(k, 25) * prod(F(i, i - 1) for i in z)
                if F(2 * rate - 1, 2000) <= s < F(2 * rate + 1, 2000):
                    return c, k, z, s


for rate, left, c in [(177, 2, 4), (52, 3, 2)]:
    result = minimum(rate, left)
    print("minimum", rate, result)
    assert result[0] == c
# Alternate example allowing four initial deaths before a censor.
assert F(2, 25) * prod(F(i, i - 1) for i in [21, 9, 5, 3]) == F(567, 3200)
for p, direction in [(0.880, 1), (0.392, -1)]:
    se = 2 / sqrt(45)
    z = NormalDist().inv_cdf(1 - p / 2) * direction
    print(
        "illustration",
        p,
        [round(exp((z + offset) * se), 5) for offset in [0, -1.96, 1.96]],
    )
lim = ET.fromstring(
    source(
        4815882,
        "PMC4815882.1.xml",
        "72af77752b7b11acced617a1c62c6b1a371b01429640aa0dd45685c6f10447c9",
    )
)
for node in ("abstract", "body"):
    print(
        node,
        [
            s[:230]
            for s in content(lim.find(".//" + node)).split(". ")
            if "15.9 months" in s or "15.3 months" in s
        ],
    )
# OS panels. Manually chosen early and late windows relative to half.
# Time axis given by zero pixel, second labelled pixel and its month value.
for id, name, digest, half, axis, windows, medians in [
    (
        5654166,
        "crt-2016-546f2.jpg",
        "389782e95fba042a7358ee6ccb4a20b15cec75714194a25e47cfe1ec1463b34e",
        112,
        (387, 597, 36),
        (418, 470),
        (7, 10),
    ),
    (
        4815882,
        "bjc2015371f2.jpg",
        "6d311cc5071f311d6b34a0cd3d4f4180c04fa34ba7b7a5b3ccdbf5578ee6b9c0",
        128,
        (438, 703, 48),
        (505, 555),
        (15.3, 15.9, 19.2, 19.9),
    ),
    (
        5455702,
        "JCO.2016.69.7391f2.jpg",
        "1e5b124994b6ebac563d41b0b2ad9b5cb288120db62a8e9681e980d8dfd3aced",
        76,
        (57, 241, 72),
        (77, 90),
        (10.6, 10.7),
    ),
]:
    pm = pdf.Pixmap(source(id, name, digest))
    a = (
        np.frombuffer(pm.samples, dtype=np.uint8)
        .reshape(pm.height, pm.width, -1)
        .mean(axis=2)
    )
    start, end, last = axis
    print(id, [(x, (x - start) * last / (end - start)) for x in windows])
    for j, x in enumerate(windows):
        for threshold in (190, 220):
            ys = (
                np.where(
                    a[half - 54 : half + 54, x - 2 : x + 3].min(axis=1) < threshold
                )[0]
                + half
                - 54
            )
            assert len(ys) > 0 and (
                ys.max() < half - 2 if j == 0 else ys.min() > half + 2
            )
        assert all(
            (m > (x - start) * last / (end - start)) == (j == 0) for m in medians
        )

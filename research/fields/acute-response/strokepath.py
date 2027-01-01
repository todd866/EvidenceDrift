"""Audit endpoint and person-time choices using public aggregate reports."""

from pathlib import Path
from urllib.request import urlopen
from hashlib import sha256
import xml.etree.ElementTree as ET
import numpy as np
from scipy.stats import t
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


def text(x):
    return " ".join("".join(x.itertext()).split())


add = ET.fromstring(
    source(
        5836583,
        "PMC5836583.1.xml",
        "e918449ad13c5bc2d7417336071f93ad88f53f0fed592f18b5fd7fe43a454bc8",
    )
)
alvi = ET.fromstring(
    source(
        9367378,
        "PMC9367378.1.xml",
        "1e544ba7f586d4176351d3313560c7e16e56f50fe739f532fff824e91e6db145",
    )
)
bou = ET.fromstring(
    source(
        6662340,
        "PMC6662340.1.xml",
        "901858be889418ea2f259c31c9c0f61ffdfa0b5c3125ca4bb58e1ea478a02382",
    )
)
doc = pdf.open(
    stream=source(
        6662340,
        "PMC6662340.1.pdf",
        "cd66d372a4d508307052b44c457d4f3c046e0d097649f66df823be71fdb2a5c3",
        "boule.pdf",
    ),
    filetype="pdf",
)
for i, terms in [
    (3, ["2.19%", "0.80 (95% CI 0.67", "594"]),
    (5, ["4186", "1532", "0.92 (0.76", "0.68 (0.48"]),
]:
    assert all(k in " ".join(doc[i - 1].get_text().split()) for k in terms)
for xml, keys in [
    (
        add,
        [
            "January 2002",
            "16 strokes and one TIA",
            "73 strokes and 12 TIAs",
            "238 (32.9)",
            "46 (6.4)",
        ],
    ),
    (alvi, ["2001–2012", "506 (70%)", "151 (21%)"]),
    (bou, ["594", "534", "4186", "1532", "1.62%", "2.19%"]),
]:
    for k in keys:
        assert k in text(xml), k
source(
    12882525,
    "40959_2025_439_Fig2_HTML.jpg",
    "c84f7400441635554ebf4f29c187ed1c3a626eea26f3bcae5db81414e7483bbb",
    "cardio2.jpg",
)


def pool(y, v):
    from scipy.optimize import minimize_scalar

    df = len(y) - 1

    def cost(z):
        w = 1 / (v + z)
        return (
            np.log(v + z).sum()
            + np.log(w.sum())
            + sum(w * (y - np.average(y, weights=w)) ** 2)
        )

    tau = minimize_scalar(
        cost, bounds=(0, 3), method="bounded", options={"xatol": 1e-12}
    ).x
    w = 1 / (v + tau)
    mu = np.average(y, weights=w)
    se = 1 / np.sqrt(w.sum())
    kh = se * np.sqrt(sum(w * (y - mu) ** 2) / df)
    print("ratios", np.exp(y), "weights", w / w.sum(), "tau2", tau)
    for label, half in [("normal", 1.96 * se), ("KH", t.ppf(0.975, df) * kh)]:
        print(label, np.exp(mu + np.array([0, -half, half])))
    return np.exp(mu)


a, s, b, u = np.array(
    [[16, 921.60, 73, 2530.50], [110, 6812, 56, 2241], [273, 18862.50, 332, 18802.50]]
).T
y = np.log(a * u / b / s)
v = 1 / a + 1 / b
print("Table 2 days converted", 4186 * 594 / 365, 1532 * 534 / 365)
print("annual rates from figure", 100 * 110 / 6812, 100 * 56 / 2241)
assert round(pool(y, v), 2) == 0.74
print("change only Boulet point, refit variance")
y[1] = np.log(1.62 / 2.19)
pool(y, v)
print("drop Boulet")
pool(y[::2], v[::2])
print("adjusted HRs, separate synthesis using Table 2 upper bound for Boulet")
hr, l, h = np.array([[0.42, 0.21, 0.83], [0.68, 0.48, 0.98], [0.70, 0.54, 0.92]]).T
pool(np.log(hr), ((np.log(h) - np.log(l)) / 3.92) ** 2)

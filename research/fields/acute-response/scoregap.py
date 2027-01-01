"""Check the cohort conservation rule and re-pool Figure 4."""

from pathlib import Path
from urllib.request import urlopen
from hashlib import sha256
import xml.etree.ElementTree as ET
import pymupdf as pdf
import numpy as np
from scipy.special import logit, expit


def get(id, name, digest, local=None):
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


a = ET.fromstring(
    get(
        9367378,
        "PMC9367378.1.xml",
        "1e544ba7f586d4176351d3313560c7e16e56f50fe739f532fff824e91e6db145",
    )
)
doc = pdf.open(
    stream=get(
        9367378,
        "PMC9367378.1.pdf",
        "b4f376b48c3de02e71629cb0818681340edd2677a8289b25e33abc7e95336263",
        "alvi.pdf",
    ),
    filetype="pdf",
)
get(
    9367378,
    "cancers-14-03651-g005.jpg",
    "54f3fdbacc00b9d9f676b2b71f8dfd2e562b49af3e43ecc5dfd7c60d30efa8fd",
    "alv5.jpg",
)
get(
    12882525,
    "40959_2025_439_Fig4_HTML.jpg",
    "3d750a4f1e49d9eb2ea7cddd9012b6034d1849f6c99ff2c81b6c0a430f1a4b99",
    "cardio4.jpg",
)
ok = ET.fromstring(
    get(
        5330677,
        "PMC5330677.1.xml",
        "45bc4c303158d282fc9dab4e999292dfe6890d0afa2177e9d463ec1d3c6a6ce7",
    )
)


def rows(article, i):
    return [
        [" ".join("".join(c.itertext()).split()) for c in r]
        for r in list(article.iter("table-wrap"))[i - 1].iter("tr")
    ]


def page(i):
    return " ".join(doc[i - 1].get_text().split())


assert "53 45 (15.5%) 27 139 123 (17%)" in page(10)
assert rows(a, 8)[-1][-3:] == ["27", "139", "123 (17%)"]
assert "predicted rate of 19" in "".join(a.itertext())
for model, r, i in zip(
    ["USPSTF", "PCE", "FRS"],
    [r for r in rows(a, 4) if r[0] == "Total"],
    [5, 6, 6],
    strict=True,
):
    assert model + " " + " ".join(r) in page(i)
    n, e, p = [sum(int(r[k].split()[0]) for k in (j, j + 4)) for j in (2, 3, 4)]
    print(
        model,
        "classified",
        n,
        e,
        p,
        "missing",
        723 - n,
        139 - e,
        123 - p,
        "upper bound",
        p + min(723 - n, 139 - e),
    )
    assert 123 - p > 139 - e
print("rate ratio", 27 / 19, 26.5 / 19.5, 27.5 / 18.5)
print(
    "Okoye",
    [(r[0], r[1]) for r in rows(ok, 2) if "statin" in r[0].lower() and len(r) > 1],
)


def pool(a, b, c, d):
    x, n = np.array([a, b, c, d]).T
    y = logit(x / n)
    v = 1 / x + 1 / (n - x)

    def f(t):
        w = 1 / (v + t)
        return (
            np.log(v + t).sum()
            + np.log(w.sum())
            + sum(w * (y - np.average(y, weights=w)) ** 2)
        )

    w = 1 / v
    t = max(
        0,
        (sum(w * (y - np.average(y, weights=w)) ** 2) - 3)
        / (w.sum() - w @ w / w.sum()),
    )
    w = 1 / (v + t)
    print(
        t,
        w / w.sum(),
        expit(np.average(y, weights=w) + np.array([0, -1.96, 1.96]) / w.sum() ** 0.5),
    )


pool((38, 115), (231, 344), (274, 723), (171, 195))
pool((38, 71), (242, 443), (274, 697), (171, 195))
pool((38, 71), (142, 344), (274, 697), (171, 195))
pool((38, 71), (242, 443), (359, 706), (171, 195))
pool((38, 71), (242, 443), (234, 689), (171, 195))

"""FAST-Forward nodal sensitivity. PyMuPDF, Python 3.11+. Aggregates only."""

import pymupdf
from hashlib import sha256
from pathlib import Path
from urllib.request import urlopen

url = "https://api.repository.cam.ac.uk/server/api/core/bitstreams/cadb4ac1-01ec-4e74-aa1e-efd1310ed258/content"
file = Path("nodal.pdf")
data = file.read_bytes() if file.exists() else urlopen(url, timeout=60).read()
assert (
    sha256(data).hexdigest()
    == "1481536f7e482cf3d140f22a74b1b58a6055aa5bbf223734cf9d159b95be2047"
)
pdf = pymupdf.open(stream=data, filetype="pdf")


def text(i):
    return " ".join(pdf[i - 1].get_text().replace("\u200b", "").split())


assert "107 in 40 Gy/15Fr, 116 in 26 Gy/5Fr and 77 in 27 Gy/5Fr" in text(3)
assert "143 in 40 Gy/15Fr, 146 in 26 Gy/5Fr and 87 in 27 Gy/5Fr" in text(3)
assert "11 (10) 5 (4) 13 (11) 1 (−6, 8); p = 0.41" in text(6)
assert "p = 0.49" in text(2)
# The CONSORT image on PDF page 4 was read visually.
assert 108 + 121 + 78 == 307 and 107 + 116 + 77 == 300
assert (143 - 107, 146 - 116) == (36, 30)
from math import sqrt, hypot, comb
from statistics import NormalDist

z = NormalDist().inv_cdf(0.95)


def Wilson(a, n):
    p = a / n
    mid = (p + z * z / (2 * n)) / (1 + z * z / n)
    w = z * sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / (1 + z * z / n)
    return mid - w, mid + w


def bounds(a, n, b, m):
    p, q = a / n, b / m
    d = q - p
    lo, hi = Wilson(a, n)
    l, h = Wilson(b, m)
    w = z * sqrt(p * (1 - p) / n + q * (1 - q) / m)
    return d, d - w, d + w, d - hypot(hi - p, q - l), d + hypot(p - lo, h - q)


def show(t):
    return tuple(round(x * 100, 3) for x in t)


print("available", show(bounds(11, 107, 13, 116)))
for a in (0, 1):
    for b in range(6):
        print(a, b, show(bounds(11 + a, 108, 13 + b, 121)))

assert all(bounds(11 + a, 108, 13 + b, 121)[0] < 0.10 for a in (0, 1) for b in range(6))


def prob(n, m, p, q):
    def mass(i, t, x):
        return comb(t, i) * x**i * (1 - x) ** (t - i)

    return [
        sum(
            mass(a, n, p) * mass(b, m, q)
            for a in range(n + 1)
            for b in range(m + 1)
            if bounds(11 + a, 107 + n, 13 + b, 116 + m)[j] >= 0.10
        )
        for j in [2, 4]
    ]


for n, m in [(1, 5), (36, 30)]:
    for a in ([0, 1] if n == 1 else [4]):
        print(
            "extra control, short, control cases, first short count for Wald, Newcombe, point",
            n,
            m,
            a,
            [
                next(
                    (
                        b
                        for b in range(m + 1)
                        if bounds(11 + a, 107 + n, 13 + b, 116 + m)[k] >= 0.10
                    ),
                    None,
                )
                for k in (2, 4, 0)
            ],
        )
    for p, q in [(0.1, 0.1), (0.1, 0.2), (0.1, 0.3), (0.2, 0.2)]:
        print(n, m, p, q, show(prob(n, m, p, q)))
pool = 24 / 223
print(
    "one sided pooled P",
    1
    - NormalDist().cdf(
        (13 / 116 - 11 / 107) / sqrt(pool * (1 - pool) * (1 / 116 + 1 / 107))
    ),
)

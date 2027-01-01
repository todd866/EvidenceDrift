"""Figure D9. Manual transcription from the pinned PDF image. No fitted inputs required."""

from urllib.request import urlopen
from pathlib import Path
from hashlib import sha256
import pymupdf

url = "https://repository.icr.ac.uk/bitstreams/7abf3c6b-87fc-416b-874f-4a672f3c1070/download"
path = Path("ten.pdf")
data = path.read_bytes() if path.exists() else urlopen(url, timeout=60).read()
assert (
    sha256(data).hexdigest()
    == "7ea3fd9c28e9829d041c02912d7b18920ae50a9fa6031a7b7531bd6dfb063536"
)
doc = pymupdf.open(stream=data, filetype="pdf")
caption = " ".join(doc[36].get_text().split())
assert "Figure D9:" in caption and "P-value = test for overall effect" in caption
assert "Locoregional recurrence 40 Gy 10/180" in " ".join(doc[35].get_text().split())
from math import log, exp, hypot, sqrt, erfc
from statistics import NormalDist

z = NormalDist().inv_cdf(0.975)
rows = [
    ((0.66, 0.42, 1.05), (1.04, 0.30, 3.60), (0.70, 0.45, 1.08), 0.500),
    ((0.94, 0.74, 1.19), (1.17, 0.71, 1.93), (0.98, 0.79, 1.21), 0.427),
    ((0.94, 0.76, 1.17), (1.19, 0.73, 1.94), (0.98, 0.80, 1.19), 0.388),
    ((1.05, 0.86, 1.27), (1.19, 0.76, 1.85), (1.07, 0.89, 1.28), 0.618),
]


def p(u):
    return erfc(abs(u) / sqrt(2))


def unpack(row):
    m, l, h = row
    return log(m), log(h / l) / (2 * z)


def pool(a, b):
    x, s = a
    y, t = b
    w = s * s / (s * s + t * t)
    return (x * (1 - w) + y * w, s * t / hypot(s, t)), w, p((y - x) / hypot(s, t))


def outer(row):
    m, l, h = row
    return p(
        abs(log(m - 0.005 if m < 1 else m + 0.005))
        * 2
        * z
        / log((h - 0.005) / (l + 0.005))
    ), p(
        abs(log(m + 0.005 if m < 1 else m - 0.005))
        * 2
        * z
        / log((h + 0.005) / (l - 0.005))
    )


# Constructed compatible log HRs and standard errors from minimising
# rounding residuals. These are NOT the authors' unrounded estimates.
witnesses = [
    (-0.4136659339, 0.2356583751, 0.0414663796, 0.6326000922),
    (-0.0644719924, 0.1214612174, 0.1591580666, 0.2541017343),
    (-0.0609144329, 0.1103967725, 0.1745076797, 0.2494452888),
    (0.0465523966, 0.0995738051, 0.1705677129, 0.2276909909),
]


def trio(m, s):
    return [exp(m), exp(m - z * s), exp(m + z * s)]


for label, (a, b, c, v), (x, s, y, t) in zip("ABCD", rows, witnesses, strict=True):
    assert abs(c[0] - 1) > 0.005
    low, high = outer(c)
    assert high < v - 0.0005 or low > v + 0.0005
    combined, _, q = pool((x, s), (y, t))
    for src, fit in [(a, (x, s)), (b, (y, t)), (c, combined)]:
        assert all(abs(i - j) < 0.005 for i, j in zip(src, trio(*fit)))
    assert abs(q - v) < 0.0005 and abs(y - x) < hypot(s, t)
    _, w, rough = pool(unpack(a), unpack(b))
    m, se = unpack(c)
    h1, e1 = unpack(a)
    h2, e2 = unpack(b)
    print(
        label,
        "printed, pooled Wald, envelope, heterogeneity from rounded, witness, nodal weight, HR ratio and interval",
    )
    print(v, p(m / se), (low, high), rough, q, w, trio(h2 - h1, hypot(e1, e2)))

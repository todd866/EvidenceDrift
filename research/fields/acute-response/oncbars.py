"""Check Fig 5e from line positions alone. PyMuPDF, NumPy and SciPy."""

from hashlib import sha256
from itertools import product
from urllib.request import urlopen
import pymupdf
import numpy as np
from scipy.stats import t

url = "https://pmc-oa-opendata.s3.amazonaws.com/PMC5447866.1/PMC5447866.1.pdf"
data = urlopen(url, timeout=60).read()
if (
    sha256(data).hexdigest()
    != "bcaf323378a27191e4e723524243ec1af4c970bddb3b94f4e474d85ac9cf1243"
):
    raise ValueError("article changed")
doc = pymupdf.open(stream=data, filetype="pdf")
(img,) = doc[5].get_images()
pix = pymupdf.Pixmap(doc, img[0])
assert (pix.height, pix.width, pix.n) == (4558, 3340, 3)
a = np.frombuffer(pix.samples, dtype=np.uint8).reshape(pix.height, pix.width, pix.n)[
    :, :, 0
]


def lines(x, y, cut):
    # Long horizontal runs distinguish caps and means from markers.
    dark = (a[y : y + 440, x - 125 : x + 125] < cut).sum(1)
    v = np.flatnonzero(dark >= 80)
    strips = np.split(v, np.where(np.diff(v) > 1)[0] + 1)
    ends = [y + (s[0] + s[-1]) / 2 for s in strips]
    top, mid, bot, axis = ends
    assert all(100 <= max(dark[s]) <= 130 for s in (strips[0], strips[2]))
    assert 200 <= max(dark[strips[1]]) <= 230
    assert abs((top + bot) / 2 - mid) <= 1
    return mid, (bot - top) / 2


panels = [
    ("UBR5", 561, 891, 3392, 0.0190),
    ("Dyrk2", 1443, 1772, 3392, 0.0007),
    ("Cdh1", 561, 891, 4042, 0.0138),
    ("MOAP-1", 1443, 1772, 4042, 0.1731),
]


def measure(cut):
    for name, x1, x2, y, p in panels:
        u, s = lines(x1, y, cut)
        v, r = lines(x2, y, cut)
        yield name, abs(u - v), s, r, p


def test(m, n, d, s, r):
    df = m + n - 2
    var = ((m - 1) * s * s + (n - 1) * r * r) / df
    return float(2 * t.sf(abs(d) / (var * (1 / m + 1 / n)) ** 0.5, df))


def fits(m, n, row, e, sem=False):
    # Each centre can move e source pixels. A mean gap can move 2e,
    # each SD (half a cap separation) can move e. Relax symmetry.
    _, d, s, r, p = row
    a, b = (m**0.5, n**0.5) if sem else (1, 1)
    low = test(m, n, d + 2 * e, (s - e) * a, (r - e) * b)
    high = test(m, n, max(0, d - 2 * e), (s + e) * a, (r + e) * b)
    return low <= p + 0.00005 and high >= p - 0.00005


def required(m, n, row):
    left, right = 0, 25
    assert fits(m, n, row, right)
    for _ in range(30):
        mid = (left + right) / 2
        if fits(m, n, row, mid):
            right = mid
        else:
            left = mid
    return right


sizes = list(product(range(9, 12), range(7, 10)))
for cut in [100, 140, 180]:
    measured = list(measure(cut))
    for e in (1, 2, 3):
        for sem in (False, True):
            good = [
                (m, n)
                for m, n in sizes
                if all(fits(m, n, row, e, sem) for row in measured)
            ]
            print(cut, e, "SEM" if sem else "SD", good)
for row in measure(140):
    name, d, s, r, p = row
    print(name, "gap, SDs, print", d, s, r, p)
    for m, n in [(9, 7), (10, 9), (11, 9)]:
        print(m, n, round(test(m, n, d, s, r), 6), round(required(m, n, row), 3))

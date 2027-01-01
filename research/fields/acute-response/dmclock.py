"""Time and rounding audit of the two DMFS rows. Requires NumPy."""

from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
from urllib.request import urlopen
from itertools import product
import numpy as np

path = Path("rtTab3_HTML.jpg")
data = (
    path.read_bytes()
    if path.exists()
    else urlopen(
        "https://pmc-oa-opendata.s3.amazonaws.com/PMC12570484.1/12885_2025_15038_Tab3_HTML.jpg",
        timeout=45,
    ).read()
)
if (
    sha256(data).hexdigest()
    != "b55760fbdfd5ed505778f8c9523a28c526353fbb80c92ea4d9f1a3637cf4c144"
):
    raise ValueError("Table image changed")


# Review Table 3, statin group first. Combined event totals include Cuaron.
def pool(x, z):
    a, n, c, m = np.array([[x, 382, z, 1299], [265, 273, 452, 481]]).T
    y = np.log(a * (m - c) / (n - a) / c)
    v = 1 / a + 1 / (n - a) + 1 / c + 1 / (m - c)
    w = 1 / v
    q = sum(w * (y - np.average(y, weights=w)) ** 2)
    tau = max(0, (q - 1) / (sum(w) - w @ w / sum(w)))
    w = 1 / (v + tau)
    ci = np.exp(np.average(y, weights=w) + np.array([0, -1.96, 1.96]) / sum(w) ** 0.5)
    return ci, w[0] / sum(w)


ci, weight = pool(367, 1221)
print("published rows", ci, weight)
assert ci.round(2).tolist() == [1.73, 1.09, 2.75]
assert round(382 * 0.96) == 367 and round(1299 * 0.94) == 1221


def possibilities(n, p):
    return [i for i in range(1, n) if (2 * p - 1) * n <= 200 * i < (2 * p + 1) * n]


for p, q in [(96, 94), (89, 90)]:
    counts = list(product(possibilities(382, p), possibilities(1299, q)))
    out = np.array([pool(x, z)[0] for x, z in counts])
    print(p, q, len(out), out.min(axis=0), out.max(axis=0), sum(out[:, 1] <= 1))
print("alternative integer example", pool(365, 1227))
# Primary paper Results, DMFS. Inputs are tenths of a percent.
for name, values, h in [
    ("all", (960, 940, 890, 900), 10),
    ("high risk", (884, 852, 717, 778), 1),
]:
    bounds = []
    for signs in product([-1, 1], repeat=4):
        a, b, c, d = [F(2 * x + s * h, 2000) for x, s in zip(values, signs)]
        bounds.append([a - b, c - d, c / a - d / b])
    arr = np.array(bounds, dtype=float) * 100
    print(name, "percentage points", arr.min(axis=0), arr.max(axis=0))
print("high risk conditional", 717 / 884, 778 / 852)

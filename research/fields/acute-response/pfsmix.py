"""Reconstruct Shokr Table 3 PFS. Synthetic strata, no patient records."""

from hashlib import sha256
from pathlib import Path
from urllib.request import urlopen
from fractions import Fraction as F
import numpy as np
from scipy.stats import norm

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
# Manual transcription in printed order. PFS events and totals, statin first.
rows = np.array([[147, 220, 426, 748], [3, 15, 1, 15], [3, 18, 3, 17]])
assert rows.sum(axis=0).tolist() == [153, 253, 430, 780]


def estimate(indices):
    a, n, c, m = rows[indices].T
    logor = np.log(a * (m - c) / ((n - a) * c))
    var = 1 / a + 1 / (n - a) + 1 / c + 1 / (m - c)
    w = 1 / var
    q = np.sum(w * (logor - np.average(logor, weights=w)) ** 2)
    tau2 = max(0, (q - len(w) + 1) / (w.sum() - w @ w / w.sum())) if len(w) > 1 else 0
    w = 1 / (var + tau2)
    mu = np.average(logor, weights=w)
    se = w.sum() ** -0.5
    ci = np.exp(mu + np.array([0, -1.96, 1.96]) * se)
    print(
        indices,
        "Q",
        q,
        "weights",
        w / w.sum(),
        "OR with CI",
        ci,
        "p",
        2 * norm.sf(abs(mu / se)),
    )
    return ci, w / w.sum()


ci, w = estimate([0, 1, 2])
assert ci.round(2).tolist() == [1.52, 1.12, 2.07] and round(w[0] * 100, 1) == 95.3
for indices in [[0], [1, 2], [0, 2], [0, 1]]:
    estimate(indices)
# Synthetic completions only. The pooled 968-person stratum proportions
# serve as one common target distribution for both treatment groups.
for k in range(-6, 7):
    a, b, c, d = 114 + k, 228 + 4 * k, 33 - k, 198 - 4 * k
    assert [a + c, 143 + 77, b + d, 286 + 462] == rows[0].tolist()
    assert 0 < a < 143 and 0 < b < 286 and 0 < c < 77 and 0 < d < 462
    da = F(a, 143) - F(b, 286)
    db = F(c, 77) - F(d, 462)
    assert da == F(-2 * k, 286) and db == F(-2 * k, 462)
    std = (324 * da + 644 * db) / 968
    if k in [-6, 0, 6]:
        print(k, (a, b, c, d), [float(100 * r) for r in (da, db, std)])

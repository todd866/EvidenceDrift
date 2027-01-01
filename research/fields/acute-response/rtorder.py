"""Table 3 transcription, inverse-variance reconstruction and label sensitivity."""

from hashlib import sha256
from pathlib import Path
from urllib.request import urlopen
from itertools import permutations
import numpy as np
from scipy.stats import t, chi2, f
from scipy.optimize import minimize_scalar

for name, digest in [
    ("Tab3", "b55760fbdfd5ed505778f8c9523a28c526353fbb80c92ea4d9f1a3637cf4c144"),
    ("Fig2", "c112060f1e39a30daa95d5019c7fe5f0b3256be680bd64b5bedbc3f77ff3b42f"),
]:
    path = Path("rt" + name + "_HTML.jpg")
    data = (
        path.read_bytes()
        if path.exists()
        else urlopen(
            "https://pmc-oa-opendata.s3.amazonaws.com/PMC12570484.1/12885_2025_15038_"
            + name
            + "_HTML.jpg",
            timeout=45,
        ).read()
    )
    if sha256(data).hexdigest() != digest:
        raise ValueError(name)
# Table 3 overall survival, in print order. Events and totals, statins first.
a = np.array(
    [
        [164, 191, 577, 747],
        [178, 189, 452, 502],
        [319, 506, 1513, 2428],
        [240, 273, 416, 481],
        [1, 15, 2, 15],
        [152, 175, 218, 272],
        [27, 36, 225, 352],
        [81, 305, 134, 443],
        [77, 140, 92, 280],
        [190, 280, 145, 192],
        [5, 18, 3, 17],
    ]
)
print(a.sum(axis=0))


def effects(a):
    x, n, z, m = a.T
    return np.log(x * (m - z) / z / (n - x)), 1 / x + 1 / (n - x) + 1 / z + 1 / (m - z)


y, v = effects(a)
print(np.exp(y))


def fit(x, y=y, v=v):
    X = np.column_stack((np.ones(len(y)), x))
    df = len(y) - X.shape[1]

    def cost(tau, full=False):
        w = 1 / (v + tau)
        q = X.T * w
        A = q @ X
        B = np.linalg.inv(A)
        b = B @ q @ y
        r = sum(w * (y - X @ b) ** 2)
        if full:
            se = (B[-1, -1] * r / df) ** 0.5
            return np.array(
                [
                    b[-1],
                    se,
                    2 * t.sf(abs(b[-1]) / se, df),
                    b[-1] - t.ppf(0.975, df) * se,
                    b[-1] + t.ppf(0.975, df) * se,
                    tau,
                    r,
                ]
            )
        return -np.log(w).sum() + np.linalg.slogdet(A)[1] + r

    tau = minimize_scalar(
        cost, bounds=(0, 3), method="bounded", options={"xatol": 1e-11}
    ).x
    return cost(tau, True)


codes = np.array([3, 3, 3, 3, 5, 3, 2, 4, 1, 4, 0])


def pool(a):
    Y, V = effects(a)
    W = 1 / V
    q = sum(W * (Y - np.average(Y, weights=W)) ** 2)
    tau = max(0, (q - len(Y) + 1) / (W.sum() - sum(W**2) / W.sum()))
    w = 1 / (V + tau)
    print(
        "pool",
        np.exp(
            np.average(Y, weights=w) + np.array([0, -1.96, 1.96]) / np.sqrt(w.sum())
        ),
        1 - (len(Y) - 1) / q,
        tau,
    )


pool(a)
pool(np.delete(a, 4, axis=0))
assert a.sum(axis=0).tolist() == [1434, 2128, 3777, 5729]
assert np.allclose(
    np.exp(y).round(2),
    [1.79, 1.79, 1.03, 1.14, 0.46, 1.64, 1.69, 0.83, 2.50, 0.68, 1.79],
)
# Code indices below identify labels only. Each permutation specifies ranks.
labels = [
    "head-neck",
    "oesophageal",
    "glioblastoma",
    "prostate",
    "NSCLC",
    "brain-metastases",
]
outcomes = {}
for p in permutations(range(1, 7)):
    out = fit(np.array(p)[codes])
    outcomes[p] = out
    if np.allclose(out[[0, 3, 4]].round(2), [-0.29, -0.45, -0.13]):
        print("rounded match", sorted(labels, key=lambda k: p[labels.index(k)]), out)
res = np.array(list(outcomes.values()))
print(
    "below .05, below .01, p range",
    sum(res[:, 2] < 0.05),
    sum(res[:, 2] < 0.01),
    res[:, 2].min(),
    res[:, 2].max(),
)
print("alphabetic", outcomes[(3, 4, 2, 6, 5, 1)])
print(
    "matches five displayed ranks with head-neck inserted",
    sum(
        np.allclose(r[[0, 3, 4]].round(2), [-0.29, -0.45, -0.13])
        for p, r in outcomes.items()
        if list(p[1:]) == sorted(p[1:])
    ),
)
for p, out in outcomes.items():
    rev = outcomes[tuple(7 - i for i in p)]
    assert abs(out[0] + rev[0]) < 1e-5 and abs(out[2] - rev[2]) < 1e-5


# Fit independent site means, common residual heterogeneity. Compare weighted
# residual sums using the same full-model weights for both fits.
def omnibus(mask, fixed=False):
    z = codes[mask]
    Y = y[mask]
    V = v[mask]
    G = np.eye(6)[z][:, np.unique(z)]
    k = G.shape[1]
    tau = 0 if fixed else fit(G[:, 1:], Y, V)[-2]
    W = 1 / (V + tau)
    Q = sum(W * (Y - np.average(Y, weights=W)) ** 2)
    df = len(Y) - k
    means = (G.T @ (W * Y)) / (G.T @ W)
    residual = sum(W * (Y - G @ means) ** 2)
    between = Q - residual
    if fixed:
        print("common effect Q, p", between, chi2.sf(between, k - 1))
        return
    F = between / (k - 1) / (residual / df)
    print("groups, residual df, F, p, tau squared", k, df, F, f.sf(F, k - 1, df), tau)


omnibus(codes >= 0, True)
for m in [codes >= 0, codes != 1, codes != 5, (codes == 3) | (codes == 4)]:
    omnibus(m)
print("slope range", res[:, 0].min(), res[:, 0].max())

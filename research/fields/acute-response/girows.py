from pathlib import Path
from hashlib import sha256
from urllib.request import urlopen
from xml.etree import ElementTree as ET
from collections import Counter
from fractions import Fraction as F


def read(i, h):
    n = f"PMC{i}.1.xml"
    b = (
        Path(n).read_bytes()
        if Path(n).exists()
        else urlopen(
            f"https://pmc-oa-opendata.s3.amazonaws.com/PMC{i}.1/{n}", timeout=60
        ).read()
    )
    if sha256(b).hexdigest() != h:
        raise ValueError(n)
    return ET.fromstring(b)


def txt(t):
    return " ".join("".join(t.itertext()).split())


t = read(13097200, "03a8676b3ab8f7f17eccc447778cec4412c1e2a75e5809c85c9869a832fafcc2")


def appendix(k):
    rows = list(t.find(f".//table-wrap[@id='AT{k}']").iter("tr"))
    assert [txt(v) for v in rows[0]][6:10] == ["TP", "FP", "TN", "FN"]
    return [[txt(v) for v in r] for r in rows[1:]]


def layout(r):
    a, b, c, d, n, m, total = map(int, r[-7:])
    return ((a + d, b + c) == (n, m), (a + c, b + d) == (n, m), n + m == total)


for k in range(1, 6):
    rows = appendix(k)
    print(
        k,
        len(rows),
        Counter((x, y) for x, y, z in map(layout, rows)),
        sum(not layout(r)[2] for r in rows),
        sum(layout(r)[0] and layout(r)[2] for r in rows),
    )
# Figure 5a top to bottom, with one-based appendix A4 row IDs. Use first
# identical Ye row for its one plotted match. Zero leaves a row unassigned.
ids = [
    27,
    7,
    23,
    17,
    13,
    22,
    11,
    16,
    2,
    12,
    8,
    6,
    9,
    14,
    28,
    10,
    15,
    19,
    4,
    29,
    21,
    24,
    0,
    5,
    3,
    18,
    20,
    30,
    0,
    1,
]
se = [
    71,
    83,
    35,
    59,
    78,
    62,
    63,
    53,
    43,
    83,
    80,
    91,
    70,
    70,
    75,
    92,
    53,
    49,
    66,
    43,
    41,
    74,
    95,
    68,
    93,
    48,
    57,
    68,
    37,
    83,
]
sp = [
    54,
    78,
    29,
    34,
    13,
    11,
    74,
    43,
    87,
    80,
    73,
    58,
    80,
    65,
    75,
    52,
    40,
    55,
    69,
    79,
    6,
    87,
    78,
    53,
    74,
    48,
    22,
    74,
    59,
    76,
]


def close(x, target):
    return abs(x * 100 - target) <= F(1, 2)


a4 = appendix(4)
for i, s, c in zip(ids, se, sp):
    if not i:
        continue
    row = a4[i - 1]
    a, b, u, v, n, m, total = map(int, row[-7:])
    printed = close(F(a, a + v), s) and close(F(u, u + b), c)
    flipped = close(F(a, a + u), s) and close(F(v, v + b), c)
    auc = row[5].replace("/", ".")
    low = F(auc) - F(1, 2 * 10 ** len(auc.split(".")[1]))
    upper = 1 - (1 - F(2 * s + 1, 200)) * (1 - F(2 * c + 1, 200))
    assert flipped and not printed
    print(
        i,
        printed,
        flipped,
        layout(row)[:2],
        auc,
        round(float(upper), 4),
        "collision" if low > upper else "",
    )

import numpy as np
from scipy.special import roots_jacobi, expit, logit, logsumexp
from scipy.optimize import minimize


def pool(rows, k=24):
    # Bivariate binomial / logit-normal likelihood. Change variables to
    # probabilities and integrate the two beta kernels by Gauss-Jacobi.
    def nodes(hits, misses):
        v, w = roots_jacobi(k, misses - 1, hits - 1)
        return logit((1 + v) / 2), np.log(w / w.sum())

    def grid(a, b, u, v):
        x, sx = nodes(a, v)
        y, sy = nodes(u, b)
        return np.stack(
            np.broadcast_arrays(x[:, None], y[None, :], sx[:, None] + sy[None, :])
        )

    x, y, lw = np.stack([grid(*r) for r in rows], axis=1)

    def loss(z):
        p, q, s, t, w = z
        r = np.tanh(w)
        a = (x - p) * np.exp(-s)
        b = (y - q) * np.exp(-t)
        d = 1 - r * r
        return -np.sum(
            logsumexp(lw - (a * a + b * b - 2 * r * a * b) / (2 * d), axis=(1, 2))
            - s
            - t
            - 0.5 * np.log(d)
        )

    res = minimize(
        loss,
        [0.8, 0.4, 0, 0, 0],
        method="L-BFGS-B",
        bounds=[(-6, 6)] * 2 + [(-4, 2)] * 2 + [(-3, 3)],
        options={"ftol": 1e-12},
    )
    assert res.success, res.message
    return expit(res.x[:2])


def observed(i, repair=False):
    r = a4[i - 1]
    a, b, u, v = map(int, r[6:10])
    return (a, b, u, v) if repair and layout(r)[:2] == (True, False) else (a, b, v, u)


for repair in (False, True):
    rs = [observed(i, repair) for i in ids if i]
    print("28", repair, pool(rs), pool(rs, 48))
    print(
        "24",
        repair,
        pool(
            [observed(i, repair) for i in ids if i and any(layout(a4[i - 1])[:2])], 48
        ),
    )
for repair in (False, True):
    bad = []
    for i in ids:
        if not i:
            continue
        a, b, u, v = observed(i, repair)
        raw = a4[i - 1][5].replace("/", ".")
        eps = F(1, 2 * 10 ** len(raw.split(".")[1]))
        if F(raw) - eps > 1 - F(b * v, (a + v) * (b + u)) or F(raw) + eps < F(
            a * u, (a + v) * (b + u)
        ):
            bad.append(i)
    print("outside exact ROC envelope", repair, bad)

# Check two primary reports against the independently transcribed forest rows.
yang = txt(
    read(7360325, "e0660ef1aa888bdabdaa89f1d23e9a0da5373027bdfd822f08ec2cedb2370ef3")
)
xie = txt(
    read(7314951, "724137794fcb326c03357be7972ac3d8922c65c37358c5a60ef1c8a80d925c61")
)
assert "50 patients with CRC" in yang and "100 plasma samples" in yang
assert "sensitivity = 91.7%" in xie and "specificity = 69.0%" in xie
assert "58 CRC patients and 58 healthy controls" in xie
assert a4[23][6:] == a4[24][6:] == a4[25][6:]
assert len(set(ids) - {0}) == 28
assert sum(layout(a4[i - 1])[:2] == (True, False) for i in ids if i) == 10

# Matched-row leave-one-out sensitivity, fixed quadrature order.
kept = [i for i in ids if i]
deltas = []
for skip in kept:
    a, b = [pool([observed(i, r) for i in kept if i != skip]) for r in (False, True)]
    deltas.append(b - a)
print("leave-one-out delta range", np.min(deltas, axis=0), np.max(deltas, axis=0))

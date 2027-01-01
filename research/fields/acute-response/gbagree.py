from pathlib import Path
from urllib.request import urlopen
from hashlib import sha256
from collections import Counter
import numpy as np, csv
from scipy.special import ndtr


def get(n, url, h):
    b = Path(n).read_bytes() if Path(n).exists() else urlopen(url, timeout=45).read()
    assert sha256(b).hexdigest() == h
    return b.decode().splitlines()


r = [
    {k: int(v) for k, v in row.items()}
    for row in csv.DictReader(
        get(
            "gbsg.csv",
            "https://vincentarelbundock.github.io/Rdatasets/csv/survival/gbsg.csv",
            "9fa0fef0575d04d3273869be28405307f1b02993751498e8a0c844541cccd5d9",
        )
    )
]
ar = get(
    "GBSG2.arff",
    "https://raw.githubusercontent.com/sebp/scikit-survival/master/sksurv/datasets/data/GBSG2.arff",
    "8c1ba1df4d80216b58695d6bbc9f51284664ab37124e101d56df089851645b04",
)
x = Counter((a["hormon"], a["rfstime"], a["status"]) for a in r)
y = Counter(
    (int(a[0].strip("'") == "yes"), int(a[-2]), int(a[-1]))
    for a in csv.reader(ar)
    if len(a) == 10
)
print("matched", sum((x & y).values()))
tx, t, e = np.array([(a["hormon"], a["rfstime"], a["status"]) for a in r]).T
N = len(r)
assert x == y and N == 686 and sum(e) == 299 and sum(tx) == 246
from scipy.stats import CensoredData, logrank


def components(mask):
    order = np.argsort(t[mask])
    ids = np.flatnonzero(mask)[order]
    _, idx = np.unique(t[ids], return_index=True)
    risk = len(ids) - idx
    d = np.add.reduceat(e[ids], idx)
    weight = d * (risk - d) / np.maximum(1, risk - 1)

    def calc(agree):
        nr = np.cumsum(agree[:, ids[::-1]], axis=1)[:, ::-1][:, idx]
        p = nr / risk
        return (agree[:, ids] @ e[ids]) - p @ d, (p * (1 - p)) @ weight

    return calc


whole, yes, no = [components(mask) for mask in (tx >= 0, tx == 1, tx == 0)]


def check(a):
    def data(mask):
        return CensoredData.right_censored(t[mask], e[mask] == 0)

    return logrank(data(a), data(~a)).statistic


u, v = whole(tx[None, :])
z = (u / np.sqrt(v))[0]
assert abs(z - check(tx == 1)) < 1e-9
print("all", z, 2 * ndtr(-abs(z)))
rng = np.random.default_rng(20270102)
for k in [343, 520, 572]:
    runs = []
    for rep in range(100):
        b = np.zeros((500, N), dtype=bool)
        indices = rng.random((500, N)).argpartition(k, axis=1)[:, :k]
        np.put_along_axis(b, indices, True, axis=1)
        agree = b == tx
        a, w = whole(agree)
        a1, w1 = yes(agree)
        a0, w0 = no(agree)
        if rep == 0:
            assert np.all(b.sum(1) == k)
            for j in range(4):
                assert abs(check(agree[j]) - a[j] / np.sqrt(w[j])) < 1e-9
        runs.append([a / np.sqrt(w), (a1 + a0) / np.sqrt(w1 + w0), a])
    zs, strat, raw = np.concatenate(runs, axis=1)
    p = 2 * ndtr(-abs(zs))
    print(
        k,
        "two-sided <.05",
        sum(p < 0.05),
        "favours agreement",
        sum((p < 0.05) & (zs < 0)),
        "median",
        np.median(p),
        "stratified",
        sum(2 * ndtr(-abs(strat)) < 0.05),
    )
    print("raw mean and expectation", raw.mean(), u[0] * (2 * k / N - 1))
    if k in (520, 572):
        threshold = {520: 0.000198, 572: 0.000016}[k]
        print(
            "at least as favourable as printed threshold",
            sum((zs < 0) & (p <= threshold)),
        )

"""Paired recorded endpoints only. Input paths are the two GEO series matrices."""

import csv
import gzip
import hashlib
import sys
from pathlib import Path

import numpy as np
from scipy.stats import CensoredData, ecdf


def read(file):
    d = {}
    with gzip.open(file, "rt") as f:
        for row in csv.reader(f, delimiter="\t"):
            if not row:
                continue
            if row[0] == "!Sample_characteristics_ch1":
                k = row[1].split(":")[0]
                assert all(s.startswith(k + ":") for s in row[1:]), k
                d[k] = np.array([s.partition(":")[2].strip() for s in row[1:]])
            if row[0] == "!series_matrix_table_begin":
                break
    return d


files = [Path(v) for v in sys.argv[1:]]
assert [hashlib.sha256(f.read_bytes()).hexdigest() for f in files] == [
    "950cde4ba15f919d11cd446657798600776b1f9c84db180ff8e7c1af727780cc",
    "43b93f72f1d81838dcd2a5b6ccc3bc1875e46230dad0d7346236773a99e32b76",
]
a, b = map(read, files)

keep = b["overall survival event"] != "NA"
x = {
    k: np.stack([a[f"{ch}.{k}"].astype(int) for ch in "te"], 1)
    for k in ("rfs", "dmfs", "tdm", "os")
}
y = {
    k: np.stack(
        [
            b[f"{name} survival {field}"][keep].astype(int)
            for field in ("time_days", "event")
        ],
        1,
    )
    for k, name in [("rfs", "relapse free"), ("os", "overall")]
}

assert all(np.array_equal(v != "NA", keep) for k, v in b.items() if "survival" in k)
assert sum(keep) == 104
poor = a["veridex_risk"] == "Poor"
assert sum(poor) == 143 and sum(a["veridex_risk"] == "Good") == 55


def states(v, h):
    time, event = v.T
    assert np.isin(event, [0, 1]).all()
    # 1 = event, 0 = followed beyond horizon, -1 = unresolved
    return np.where(time > h, 0, np.where(event == 1, 1, -1))


def km(v, h, w):
    time, event = v.T
    t = np.unique(time[(time <= h) & (event == 1)])
    risk = w @ (time[:, None] >= t)
    fail = w @ ((time[:, None] == t) & (event[:, None] == 1))
    assert risk.min() > 0
    estimate = 1 - np.prod(1 - fail / risk, axis=1)
    ref = ecdf(CensoredData.right_censored(time, event == 0)).cdf.evaluate(h)
    np.testing.assert_allclose(estimate[0], ref)
    return estimate


def counts(s):
    return np.array([(s == i).sum() for i in (1, 0, -1)])


def group(ds, sel, h, keys, rng):
    n = int(sel.sum())
    w = np.vstack((np.ones(n), rng.multinomial(n, np.full(n, 1 / n), size=5000)))
    mort = states(ds["os"][sel], h)
    estimates = {}
    for k in keys:
        v = ds[k][sel]
        s = states(v, h)
        z = km(v, h, w)
        estimates[k] = z
        print(
            k,
            "event/followed/unresolved",
            counts(s),
            "KM",
            round(z[0], 5),
            "event with OS event/followed/unresolved",
            counts(mort[s == 1]),
        )
        if k == "dmfs":
            assert np.all(s[mort == 1] == 1)
            assert np.all(mort[s == -1] == -1)
            if h == 1826:
                expected = (
                    ([35, 102, 6], [23, 114, 6], 12)
                    if n == 143
                    else ([1, 52, 2], [1, 52, 2], 0)
                )
                assert (
                    counts(s).tolist(),
                    counts(mort).tolist(),
                    sum((s == 1) & (mort == 0)),
                ) == expected
            else:
                expected = (
                    ([43, 85, 15], [39, 89, 15], 4)
                    if n == 143
                    else ([7, 38, 10], [6, 38, 11], 0)
                )
                assert (
                    counts(s).tolist(),
                    counts(mort).tolist(),
                    sum((s == 1) & (mort == 0)),
                ) == expected
    return estimates


def report(x):
    print(
        "percentage points and paired bootstrap percentiles",
        np.round(100 * np.r_[x[0], np.quantile(x[1:], [0.025, 0.975])], 3),
    )


rng = np.random.default_rng(20270101)
for h in (1826, 3652):
    print("TRANSBIG", h)
    p, g = [group(x, sel, h, x.keys(), rng) for sel in (poor, ~poor)]
    for k in ("dmfs", "rfs", "tdm"):
        print(k, "excess risk separation over OS")
        report((p[k] - g[k]) - (p["os"] - g["os"]))
    if h == 1826:
        print(
            "unrestricted and nested bounds in percentage points",
            np.array([44, 1276, 374, 990]) * 100 / (143 * 55),
        )
print("GSE42568", 1826)
v = group(y, np.ones(104, bool), 1826, y.keys(), rng)
report(v["rfs"] - v["os"])

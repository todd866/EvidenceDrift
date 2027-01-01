"""GSE25055 series matrix, aggregate reconstruction and conditional randomisation."""

from scipy.stats import CensoredData, logrank as scipy_logrank
import csv, gzip, hashlib, sys
import numpy as np
from pathlib import Path
from scipy.stats import chi2

fields = {}
probes = {}
source = Path(sys.argv[1])
assert hashlib.sha256(source.read_bytes()).hexdigest() == (
    "9f8a94a9226f38d16380d776ab007c0453c3d31c9915d69562d5854baf3d6777"
)
with gzip.open(source, "rt") as f:
    for row in csv.reader(f, delimiter="\t"):
        if not row:
            continue
        if row[0] == "!Sample_characteristics_ch1":
            fields[row[1].split(":")[0]] = np.array(
                [s.partition(":")[2].strip() for s in row[1:]]
            )
        if row[0] in ("202637_s_at", "202638_s_at", "215485_s_at"):
            probes[row[0]] = np.array(row[1:], float)
time = fields["drfs_even_time_years"].astype(float)
event = fields["drfs_1_event_0_censored"].astype(int)


def score(group, select):
    g = np.eye(group.max() + 1)[group]
    z = np.zeros(g.shape[1])
    v = np.zeros((len(z), len(z)))
    for t in np.unique(time[select & (event == 1)]):
        n = g[select & (time >= t)].sum(0)
        d = g[select & (time == t) & (event == 1)].sum(0)
        N = n.sum()
        D = d.sum()
        if N <= 1:
            continue
        p = n / N
        z += d - D * p
        v += D * (N - D) / (N - 1) * (np.diag(p) - np.outer(p, p))
    return z, v


def logrank(group, select):
    z, v = score(group, select)
    return chi2.sf(z @ np.linalg.pinv(v) @ z, np.linalg.matrix_rank(v))


tn = np.logical_and.reduce(
    [fields[k] == "N" for k in ["er_status_ihc", "pr_status_ihc", "her2_status"]]
)
allrows = np.ones(len(tn), bool)
assert (len(tn), tn.sum(), event.sum(), len(probes)) == (310, 114, 66, 3)


def crosscheck(high, select):
    samples = []
    for k in (0, 1):
        idx = select & (high == k)
        samples.append(CensoredData.right_censored(time[idx], event[idx] == 0))
    value = scipy_logrank(*samples).pvalue
    np.testing.assert_allclose(value, logrank(high, select), atol=1e-10)


crosscheck(tn.astype(int), allrows)
subp = logrank(tn.astype(int), allrows)
subq = chi2.isf(subp, 1)
bound = chi2.sf(subq, 3)
print("subtype alone, statistic, upper bound", subp, subq, bound)


def split(x, nh, th):
    high = np.zeros(len(tn), int)
    for use, n in [(tn, th), (~tn, nh)]:
        ids = np.flatnonzero(use)
        ranked = ids[np.argsort(x[ids])]
        assert x[ranked[-n]] > x[ranked[-n - 1]]
        high[ranked[-n:]] = 1
    return high


def strat(high):
    scores = [score(high, s) for s in (tn, ~tn)]
    z = sum(a[1] for a, b in scores)
    v = sum(b[1, 1] for a, b in scores)
    return chi2.sf(z * z / v, 1)


target = np.array(
    [[96, 66, 21, 5, 0], [100, 78, 32, 11, 0], [54, 23, 10, 3, 0], [60, 34, 10, 2, 0]]
)
for label, x in list(probes.items()) + [
    ("mean", np.mean(list(probes.values()), axis=0))
]:
    for nh, th in [(96, 54), (100, 49), (98, 57)]:
        high = split(x, nh, th)
        g = tn * 2 + high
        risk = np.array(
            [
                [np.sum((g == j) & (time >= y)) for y in range(0, 9, 2)]
                for j in [1, 0, 3, 2]
            ]
        )
        p = logrank(g, allrows)
        print(
            label,
            nh,
            th,
            "global/TNBC/rest/stratified",
            p,
            logrank(high, tn),
            logrank(high, ~tn),
            strat(high),
        )
        if nh == 96:
            print("interior matches", np.sum(risk[:, 1:4] == target[:, 1:4]))
            if label == "mean":
                np.testing.assert_array_equal(risk, target)
                assert round(p, 4) == 0.0001
                crosscheck(high, tn)
                crosscheck(high, ~tn)
                observed = p
                adjusted = strat(high)
                print(
                    "event counts by plotted group",
                    [int(event[g == j].sum()) for j in [1, 0, 3, 2]],
                )

rng = np.random.default_rng(20270101)
stats = []
for _ in range(2000):
    high = split(rng.random(len(tn)), 96, 54)
    stats.append([logrank(tn * 2 + high, allrows), strat(high)])
p, q = np.array(stats).T
assert max(p) <= bound + 1e-12
print(
    "random global <.05, <.001, <=observed, stratified <.05, <=observed",
    *(
        int(t.sum())
        for t in [p < 0.05, p < 0.001, p <= observed, q < 0.05, q <= adjusted]
    )
)
print("global quantiles", np.quantile(p, [0, 0.5, 1]))

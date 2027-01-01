"""Run beside the pinned genegeometry.py with the same GEO directory."""

import csv, gzip, hashlib, io, sys, re, rdata
from pathlib import Path
from contextlib import redirect_stdout
import numpy as np
from scipy.stats import CensoredData, logrank, norm, ecdf

with redirect_stdout(io.StringIO()):
    import genegeometry as g

assert g.win.sum() == 199
direction = np.sign(g.tr[0][0])
assert np.all(direction[g.win] == np.sign(g.te[0][0][g.win]))


def external(filename, digest):
    path = g.checked(filename, digest)
    metadata = {}
    ix = {}
    vals = []
    with gzip.open(path, "rt") as f:
        for row in csv.reader(f, delimiter="\t"):
            if not row:
                continue
            if row[0] == "!Sample_geo_accession":
                ids = row[1:]
            if row[0] == "ID_REF":
                assert ids == row[1:]
            if row[0] == "!Sample_characteristics_ch1":
                key = row[1].split(":")[0]
                metadata[key] = np.array([v.partition(":")[2].strip() for v in row[1:]])
            if row[0] in g.mapping:
                ix.setdefault(g.mapping[row[0]], []).append(len(vals))
                vals.append(np.array(row[1:], float))
    assert not set(ids) & (g.trans[2] | g.train[2] | g.test[2])
    assert len(ids) == len(set(ids))
    a = np.array(vals)
    assert np.isfinite(a).all() and a.min() >= 0

    def predict(v):
        x = np.stack([v[ix[gene]].mean(0) for gene in g.genes])
        assert np.all(x.std(1) > 0)
        x = (x - x.mean(1, keepdims=True)) / x.std(1, keepdims=True)
        s = g.scores(x) * direction[:, None]
        return g.binary(s, len(ids) // 2)

    return predict(np.log2(1 + a)), predict(a), metadata, ids


def agreement(m):
    k, n = m.shape
    c = m.sum(0)
    pairs = k * (k - 1) // 2
    rate = (c * (k - c)).sum() / pairs / n
    assert np.isclose(rate, np.mean(np.abs(m[:, None] - m[None, :])) * k / (k - 1))
    print(
        "k, n, pair disagreement, minority >=1/4, minority >=2/5, unanimous",
        k,
        n,
        rate,
        sum(np.minimum(c, k - c) >= k * 0.25),
        sum(np.minimum(c, k - c) >= k * 0.4),
        sum(np.minimum(c, k - c) == 0),
    )
    return c > k / 2


def check(m, raw):
    pred = agreement(m[g.win])
    alt = agreement(raw[g.win])
    print("majorities change with scale", np.sum(pred != alt))
    print("individual calls change with scale", np.mean(raw[g.win] != m[g.win]))
    return pred, alt


m, raw, d, ids = external(
    "gse11121.gz", "965a52b907dd64fa5321c21059809ec9b8f75e6300102c82ee1eeacfda61d78a"
)
r, rr, _, ids2 = external(
    "gse2034.gz", "f6a99c62f0a291858f14806ad7b5faf1da159f88630d11cfe994815ff3bf9ea3"
)
assert len(ids) == 200 and len(ids2) == 286 and set(ids).isdisjoint(ids2)
print("Mainz")
pred, alt = check(m, raw)
print("Rotterdam")
rp, ra = check(r, rr)
t = d["t.dmfs"].astype(float)
e = d["e.dmfs"].astype(int)
grade = d["grade"].astype(int)
print("events", e.sum())
z = g.zscores(t, e, m)
ok = z > norm.ppf(0.975)
print(
    "held out same/opposite, unselected same direction",
    sum(ok & g.win),
    sum((z < -norm.ppf(0.975)) & g.win),
    sum(ok & ~g.win),
)
for split in [pred, alt]:
    a, b = [CensoredData.right_censored(t[ix], e[ix] == 0) for ix in (split, ~split)]
    result = logrank(a, b)
    adj = g.zscores(t, e, split[None, :].astype(float), grade)[0]
    print(
        "majority high, z, p, grade z, grade p, 5y risks",
        split.sum(),
        result.statistic,
        result.pvalue,
        adj,
        2 * norm.sf(abs(adj)),
        [ecdf(v).cdf.evaluate(60) for v in (a, b)],
    )
    np.testing.assert_allclose(
        result.statistic, g.zscores(t, e, split[None, :].astype(float))[0]
    )
if (ok & g.win).sum() > 1:
    print("three cohort survivors, post-selection")
    agreement(m[ok & g.win])
    agreement(r[ok & g.win])

obj = rdata.read_rda(
    g.checked(
        "vdx.rda", "2294522518afb9cbb1a877f69472b74e2a5f22688c8d45a0e5613b35af0b439d"
    )
)["vdx"]
df = obj.phenoData.data
df = df[df.series == "VDX"].copy()
df.index = [re.fullmatch(r"(GSM[0-9]+)\.CEL\.gz", s).group(1) for s in df.filename]
assert df.index.is_unique and set(df.index) == set(ids2)
df = df.loc[ids2]
rt = df["t.dmfs"].to_numpy(float)
revent = df["e.dmfs"].to_numpy(int)
assert np.isfinite(rt).all() and set(revent) == {0, 1} and revent.sum() == 107
rz = g.zscores(rt, revent, r)
threshold = norm.ppf(0.975)
nine = ok & g.win
assert nine.sum() == 9


def count(z):
    return int(sum(z > threshold))


print(
    "Rotterdam among 199 positive, negative, among nine positive and negative",
    count(rz[g.win]),
    count(-rz[g.win]),
    count(rz[nine]),
    count(-rz[nine]),
)
print("Rotterdam z range among nine", rz[nine].min(), rz[nine].max())


def check_vote(split, t, e):
    x, y = [CensoredData.right_censored(t[v], e[v] == 0) for v in (split, ~split)]
    result = logrank(x, y)
    print("high, z, p", split.sum(), result.statistic, result.pvalue)
    np.testing.assert_allclose(
        result.statistic, g.zscores(t, e, split[None, :].astype(float))[0]
    )


check_vote(rp, rt, revent)
check_vote(ra, rt, revent)
check_vote(r[nine].sum(0) >= 5, rt, revent)
sensitivity = []
for i in np.flatnonzero(revent):
    alt_event = revent.copy()
    alt_event[i] = 0
    v = g.zscores(rt, alt_event, r[nine])
    sensitivity.append(count(v))
print(
    "one event censored, range of same-direction hits among nine",
    min(sensitivity),
    max(sensitivity),
)
# Keep correlated predictions fixed. Shuffle the full outcome pair together.
rng = np.random.default_rng(20270104)
for matrix, sel, time, event in [
    (m, g.win, t, e),
    (r, g.win, rt, revent),
    (r, nine, rt, revent),
]:
    observed = count(g.zscores(time, event, matrix[sel]))
    null = []
    for j in range(999):
        ii = rng.permutation(len(time))
        null.append(count(g.zscores(time[ii], event[ii], matrix[sel])))
    print(
        "permutation, observed, median, p95, upper tail",
        observed,
        np.median(null),
        np.quantile(null, 0.95),
        (1 + sum(x >= observed for x in null)) / 1000,
    )

# Exploratory checks prompted by the reversed direction in Rotterdam.
print('ER categories and missing',df['er'].value_counts(dropna=False).to_dict())
er=df['er'].astype(str).to_numpy()
def reverse_test(split,mat,groups):
    z=g.zscores(rt,revent,mat,groups)
    print('stratified same, opposite',count(z),count(-z))
    print('stratified majority z',g.zscores(rt,revent,split[None,:].astype(float),groups)[0])
reverse_test(rp,r[g.win],er)
print('raw same, opposite',count(g.zscores(rt,revent,rr[g.win])),count(-g.zscores(rt,revent,rr[g.win])))
zloo=[]
for i in np.flatnonzero(revent):
    ev=revent.copy()
    ev[i]=0
    zloo.append(g.zscores(rt,ev,rp[None,:].astype(float))[0])
print('one event censored, majority z range',min(zloo),max(zloo))
print('5-year risk by majority group', [ecdf(CensoredData.right_censored(rt[sel],revent[sel]==0)).cdf.evaluate(1826) for sel in (rp,~rp)])

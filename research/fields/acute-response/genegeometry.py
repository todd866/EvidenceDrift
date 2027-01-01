"""Fixed partitions and gene-set controls. Pass GEO directory as only argument."""

import csv, gzip, sys, hashlib
from pathlib import Path
import numpy as np
from scipy.stats import CensoredData, logrank, norm

root = Path(sys.argv[1])


def checked(file, digest):
    path = root / file
    assert hashlib.sha256(path.read_bytes()).hexdigest() == digest
    return path


mapping = {}
with gzip.open(
    checked(
        "gpl96.gz", "88e0b22362bac779eb220b3b185c80faa6510a92b9358eaad159a561ab4351c4"
    ),
    "rt",
) as f:
    for line in f:
        parts = line.rstrip().split("\t")
        if (
            len(parts) > 3
            and parts[0].endswith("_at")
            and parts[2]
            and "/" not in parts[2]
            and " " not in parts[2]
        ):
            mapping[parts[0]] = parts[2]


def load(name, sha):
    metadata = {}
    probes = {}
    with gzip.open(checked(name, sha), "rt") as f:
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
            if row[0] in mapping:
                probes.setdefault(mapping[row[0]], []).append(np.array(row[1:], float))
    values = {gene: np.mean(v, axis=0) for gene, v in probes.items()}
    return metadata, values, set(ids)


trans, train, test = [
    load(
        "gse7390.gz", "950cde4ba15f919d11cd446657798600776b1f9c84db180ff8e7c1af727780cc"
    ),
    load(
        "gse55.gz", "9f8a94a9226f38d16380d776ab007c0453c3d31c9915d69562d5854baf3d6777"
    ),
    load(
        "gse65.gz", "adac6710a8452be19e0f73070668b186a282ebeb34f9aaec09c884906034f6e9"
    ),
]
assert len(trans[2] | train[2] | test[2]) == 706
genes = sorted(set.intersection(*[set(v) for _, v, _ in (trans, train, test)]))
genes = [g for g in genes if all(np.std(v[g]) > 0 for _, v, _ in (trans, train, test))]
print("genes", len(genes))
proxy = ["MKI67", "AURKA", "BIRC5", "CCNB1", "MYBL2"]
pool = [i for i, g in enumerate(genes) if g not in proxy]


def prepare(ds):
    data = np.array([ds[1][g] for g in genes])
    data = (data - data.mean(1, keepdims=True)) / data.std(1, keepdims=True)
    assert np.isfinite(data).all()
    prof = data[[genes.index(g) for g in proxy]].mean(0)
    return data, prof


def binary(scores, n):
    th = np.partition(scores, -n, axis=1)[:, [-n]]
    mask = scores >= th
    assert (mask.sum(1) == n).all()
    return mask.astype(float)


def groups(x):
    return np.argsort(np.argsort(x)) * 5 // len(x)


def zscores(time, event, masks, strata=None):
    # Vectorised two-group log-rank score with tied events.
    z = np.zeros(len(masks))
    var = np.zeros_like(z)
    if strata is None:
        strata = np.zeros(len(time))
    for s in np.unique(strata):
        ix = strata == s
        t, e = time[ix], event[ix]
        times = np.unique(t[e == 1])
        risk = (t[:, None] >= times).astype(float)
        fails = ((t[:, None] == times) & (e[:, None] == 1)).astype(float)
        n, d = risk.sum(0), fails.sum(0)
        prop = (masks[:, ix] @ risk) / n
        z += masks[:, ix] @ e - prop @ d
        var += (prop * (1 - prop)) @ (d * (n - d) / np.maximum(1, n - 1))
    assert np.all(var > 0)
    return z / np.sqrt(var)


def compare(t, e, m, prof):
    z = zscores(t, e, m)
    for i in [0, 1, len(m) - 1]:
        x, y = [
            CensoredData.right_censored(t[sel], e[sel] == 0)
            for sel in (m[i] == 1, m[i] == 0)
        ]
        np.testing.assert_allclose(logrank(x, y).statistic, z[i], atol=1e-9)
    adj = zscores(t, e, m, groups(prof))
    return z, adj


rng = np.random.default_rng(20270102)
nsets = 5000
sets = np.stack([rng.choice(pool, 76, replace=False) for _ in range(nsets)])


def scores(data):
    return np.stack([data[ix].mean(0) for ix in sets])


def report(z):
    print("reference/proxy z,p", z[:2], 2 * norm.sf(abs(z[:2])))
    for part in (z[2 : 2 + nsets], z[2 + nsets :]):
        print(
            "nominal, >=|reference|, >=reference",
            sum(abs(part) > norm.ppf(0.975)),
            sum(abs(part) >= abs(z[0])),
            sum(part >= z[0]),
        )


def dimension(s):
    # Participation ratio of the correlation matrix, via smaller sample Gram.
    z = s - s.mean(1, keepdims=True)
    z = z / np.linalg.norm(z, axis=1, keepdims=True)
    gram = z.T @ z
    return np.trace(gram) ** 2 / (gram**2).sum()


data, prof = prepare(trans)
labels = (trans[0]["veridex_risk"] == "Poor").astype(float)
assert labels.sum() == 143
rand = scores(data)
m = np.vstack(
    [
        labels,
        binary(prof[None, :], 143),
        binary(rand, 143),
        binary(rng.random(rand.shape), 143),
    ]
)
for k in ["tdm", "os"]:
    print("TRANSBIG", k)
    t = trans[0]["t." + k].astype(float)
    e = trans[0]["e." + k].astype(int)
    for horizon in (np.inf, 1826):
        print("days", horizon)
        for z in compare(np.minimum(t, horizon), e * (t <= horizon), m, prof):
            report(z)


def treated(ds):
    data, prof = prepare(ds)
    t = ds[0]["drfs_even_time_years"].astype(float)
    e = ds[0]["drfs_1_event_0_censored"].astype(int)
    m = binary(scores(data), len(t) // 2)
    return compare(t, e, m, prof), m, prof, t, e


tr, te = treated(train), treated(test)
for first, second in zip(tr[0], te[0]):
    hits = abs(first) > norm.ppf(0.975)
    matched = (abs(second) > norm.ppf(0.975)) & (first * second > 0)
    print(
        "discovery,validation,both same sign",
        hits.sum(),
        (abs(second) > norm.ppf(0.975)).sum(),
        (hits & matched).sum(),
    )
    best = np.argmax(abs(first))
    print("strongest index and z", best, first[best], second[best])
    keep = hits & matched
    print("distinct genes represented", len(np.unique(sets[keep])))
    for _, m, prof, t, e in (tr, te):
        win = m[keep]
        # Conditional description of winners, not an independent test.
        rnd = rng.random(win.shape)
        control = binary(rnd, win.shape[1] // 2)
        print(
            "partition dimension winners vs random labels",
            dimension(win),
            dimension(control),
        )
        print(
            "median absolute correlation with proliferation",
            np.median(
                np.abs(
                    (win - 0.5) @ (prof - prof.mean()) / (len(prof) * 0.5 * prof.std())
                )
            ),
        )
        print("dimension across all 5000 splits", dimension(m))
    for ds, other in ((tr, te),):
        # Conditional negative control: retain all discovery hits and
        # the validation expression matrix, permute whole follow-up pairs.
        # Do this for unstratified scores only.
        if first is not tr[0][0]:
            continue
        _, m, _, t, e = other
        null = []
        for rep in range(199):
            ix = rng.permutation(len(t))
            v = zscores(t[ix], e[ix], m[hits])
            null.append(int((v * np.sign(first[hits]) > norm.ppf(0.975)).sum()))
        print(
            "permuted validation median, 95th, max, >= observed",
            np.quantile(null, [0.5, 0.95, 1]),
            sum(v >= keep.sum() for v in null),
        )
# Transfer only the identity of the winning gene sets to TRANSBIG.
# No TRANSBIG outcome or Veridex cut enters this comparison.
rng2 = np.random.default_rng(20270103)
win = (
    (np.abs(tr[0][0]) > norm.ppf(0.975))
    & (np.abs(te[0][0]) > norm.ppf(0.975))
    & (tr[0][0] * te[0][0] > 0)
)
for name, masks in [
    ("train", tr[1]),
    ("validation", te[1]),
    ("TRANSBIG", binary(rand, 99)),
]:
    obs = dimension(masks[win])
    controls = [
        dimension(masks[rng2.choice(nsets, int(win.sum()), replace=False)])
        for _ in range(199)
    ]
    print(
        name,
        "observed, subset range, median",
        obs,
        min(controls),
        max(controls),
        np.median(controls),
    )
    # Remove correlations between genes that enter the same two sets.
    membership = np.zeros((int(win.sum()), len(genes)), dtype=np.int16)
    membership[np.arange(win.sum())[:, None], sets[win]] = 1
    overlap = membership.astype(float) @ membership.T
    disjoint = np.triu(overlap == 0, 1)
    r = np.corrcoef(masks[win])
    print(
        "disjoint count and RMS correlation",
        int(disjoint.sum()),
        np.sqrt(np.mean(r[disjoint] ** 2)),
    )
    print("RMS if uniformly random balanced labels", 1 / np.sqrt(masks.shape[1] - 1))
# Sensitivity: subtract each sample's mean standardized expression
# across the eligible pool from every set score before splitting.
adj=[]
for name,ds in [('discovery',train),('validation',test),('TRANSBIG',trans)]:
    X,_=prepare(ds)
    centered=binary(scores(X)-X[pool].mean(0),X.shape[1]//2)
    print('centered dimension all, original winners',name,dimension(centered),dimension(centered[win]))
    if name!='TRANSBIG':
        _,_,_,t,e=tr if name=='discovery' else te
        adj.append(zscores(t,e,centered))
za,zb=adj
new=(abs(za)>norm.ppf(.975))&(abs(zb)>norm.ppf(.975))&(za*zb>0)
print('centered discovery,validation,replication,overlap',int((abs(za)>norm.ppf(.975)).sum()),int((abs(zb)>norm.ppf(.975)).sum()),int(new.sum()),int((new&win).sum()))

"""Read the Angelo Lab TNBC_shareCellData.zip archive. No cell-level output."""
import hashlib
import sys
import zipfile

import numpy as np
import pandas as pd
from scipy.stats import t, ttest_ind

MARKERS = ['CD4', 'CD8', 'CD20', 'CD3', 'Ki67']
DEPTH = [10, 30, 100, 300, 1000]


def test(x, mask, check):
    # Shape: samples, cells, markers. Same means with either variance estimator.
    k, m, p = x.shape
    avg = x.mean(1)
    ss = np.square(x).sum(1)

    def stats(w):
        n = w.sum(1, keepdims=True)
        mu = (w @ avg) / n
        cell = ((w @ ss) / (n*m) - mu**2) / (n*m-1)
        sample = ((w @ np.square(avg)) / n - mu**2) / (n-1)
        return n, mu, cell, sample

    n, a, ca, sa = stats(mask)
    r, b, cb, sb = stats(1-mask)
    def welch(v, u, count):
        df = (v+u)**2 / (v**2/(n*count-1) + u**2/(r*count-1))
        return 2*t.sf(abs(a-b)/np.sqrt(v+u), df)

    pc, ps = welch(ca, cb, m), welch(sa, sb, 1)
    if check:
        left = mask[0].astype(bool)
        for data, result in [(x, pc), (avg, ps)]:
            l, h = data[left].reshape(-1, p), data[~left].reshape(-1, p)
            np.testing.assert_allclose(l.mean(0)-h.mean(0), a[0]-b[0], atol=1e-12)
            np.testing.assert_allclose(ttest_ind(l, h, equal_var=False).pvalue,
                                       result[0], atol=1e-10)
    return (pc < .05).mean(0), (ps < .05).mean(0), np.median((sa+sb)/(ca+cb), axis=0)


def run(groups, seed):
    rng = np.random.default_rng(seed)
    k = len(groups)
    mask = np.zeros((500, k))
    for row in mask:
        row[rng.choice(k, k//2, replace=False)] = 1
    out = {m: [] for m in DEPTH}
    for rep in range(20):
        cells = np.stack([v[rng.choice(len(v), max(DEPTH), replace=False)] for v in groups])
        for m in DEPTH:
            intact = cells[:, :m]
            shuffled = rng.permutation(intact.reshape(k*m, -1)).reshape(intact.shape)
            np.testing.assert_allclose(intact.sum((0, 1)), shuffled.sum((0, 1)))
            out[m].append([test(d, mask, rep == 0) for d in (intact, shuffled)])
    print('samples', k, 'cell/sample rejection, shuffled cell/sample, median variance ratio')
    for m, results in out.items():
        z = np.array(results)
        print(m, np.round(100*z[:, :, :2].mean((0, 3)).ravel(), 3),
              np.round(np.median(z[:, :, 2], axis=(0, 2)), 2))
        if m == 1000:
            print('intact cell by marker', np.round(100*z[:, 0, 0].mean(0), 3))


with zipfile.ZipFile(sys.argv[1]) as archive:
    assert hashlib.sha256(archive.read('cellData.csv')).hexdigest() == (
        '1361f2e2e19f6044bd40b1f52a4ac44b011d313722a5f670f69e961b55cefdc9')
    classified = set(pd.read_csv(archive.open('patient_class.csv'), header=None)[0])
    assert classified == set(range(1, 42))
    frame = pd.read_csv(archive.open('cellData.csv'), usecols=['SampleID', *MARKERS])
groups = {key: g[MARKERS].to_numpy(float) for key, g in frame.groupby('SampleID')}
assert len(frame) == 201656 and set(groups) == set(range(1, 45)) - {30}
assert all(len(v) >= max(DEPTH) and np.isfinite(v).all() for v in groups.values())
print(np.__version__, pd.__version__)
run(list(groups.values()), 20270101)
run([v for key, v in groups.items() if key in classified], 20270102)

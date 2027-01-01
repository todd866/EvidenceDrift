"""Aggregate return variation. Each R data frame supplies one local ID space."""
import hashlib
import io
import sys
import tarfile
from pathlib import Path

import numpy as np
import pandas as pd
import rdata

SHA = "3b5a2bf70a53b878b1eaf4ecc27253fc3349c3d24419d59393ff92111f4c96da"


def frame(x, attrs):
    keys = ("group_type", "harvest", "forager_id", "trip_id")
    return pd.DataFrame({k: x[k].reshape(-1) for k in keys})


def load(path):
    raw = Path(path).read_bytes()
    if hashlib.sha256(raw).hexdigest() != SHA:
        raise ValueError("archive changed")
    with tarfile.open(fileobj=io.BytesIO(raw)) as archive:
        for m in archive:
            if '/data/' in m.name and m.name.endswith('.rda') and 'mapkey' not in m.name:
                data = rdata.read_rda(io.BytesIO(archive.extractfile(m).read()),
                                      constructor_dict={"data.frame": frame})
                (table,) = data.values()
                yield table


def cohort(tables):
    for table in tables:
        t = table[(table.group_type == 'Independent') & (table.harvest >= 0)].copy()
        t['hit'] = t.harvest > 0
        t = t[t.groupby('forager_id').hit.transform('sum') >= 6].copy()
        if t.forager_id.nunique() >= 7:
            t['y'] = np.log1p(t.harvest)
            yield t


def metrics(t):
    g = t.groupby("forager_id")
    total = t.y.var(ddof=0)
    between = g.y.transform('mean').var(ddof=0)
    chance = (len(g)-1)/(len(t)-1)
    return len(t), total, between/total, chance


def fit(rows, weighted=False):
    n, x, y, null = np.array(rows).T
    w = n if weighted else np.ones_like(n)
    dx = x - np.average(x, weights=w)
    slope = lambda z: np.dot(w*dx, z) / np.dot(w*dx, dx)
    return slope(y), slope(y-null)


def channels(t):
    # Each record carries its hunter's success fraction and positive mean.
    g = t.groupby("forager_id")
    p = g.hit.transform("mean").to_numpy(float)
    m = (g.y.transform("sum")/g.hit.transform("sum")).to_numpy(float)
    a = (p-p.mean()) * m.mean()
    b = (m-m.mean()) * p.mean()
    c = (p-p.mean()) * (m-m.mean())
    full = g.y.transform("mean").to_numpy(float)
    np.testing.assert_allclose(full, p.mean()*m.mean()+a+b+c)
    return np.array([a.var(), b.var(), (a+b).var()-a.var()-b.var(),
                     full.var()-(a+b).var()])/t.y.var(ddof=0)


def report(path):
    tables = list(load(path))
    all_rows = list(cohort(tables))
    pos = [t[t.hit] for t in all_rows]
    print('tables, sites, local ID pairs, bare IDs, distinct positive trip keys')
    print(len(tables), len(pos), sum(t.forager_id.nunique() for t in pos),
          pd.concat(pos).forager_id.nunique(), sum(t.trip_id.nunique() for t in pos))
    for label, group in [('positive', pos), ('including recorded zeros', all_rows)]:
        rows = [metrics(t) for t in group]
        n, x, y, null = np.array(rows).T
        print(label, int(n.sum()), 'largest site share %.4f' % (max(n)/sum(n)))
        print('between fraction mean/min/max %.4f %.4f %.4f' % (y.mean(), min(y), max(y)))
        print('expected random fraction mean %.4f | r %.4f' % (null.mean(), np.corrcoef(x,y)[0,1]))
        for weighted in (False, True):
            slopes = [fit(rows[:i]+rows[i+1:], weighted)[0] for i in range(len(rows))]
            print('record' if weighted else 'site',
                  'slope %.4f excess slope %.4f omission %.4f..%.4f omit largest %.4f'
                  % (*fit(rows, weighted), min(slopes), max(slopes), slopes[np.argmax(n)]))
    print('sites with recorded zeros', sum((~t.hit).any() for t in all_rows))
    keep = [i for i,t in enumerate(all_rows) if (~t.hit).any()]
    for group in (pos, all_rows):
        rows = [metrics(group[i]) for i in keep]
        x,y = np.array(rows).T[1:3]
        print('matched ten r %.4f slope %.4f' % (np.corrcoef(x,y)[0,1], fit(rows)[0]))
    comp = np.array([channels(t) for t in all_rows])
    print('all-row mean contributions frequency size covariance product')
    print(' '.join(f'{v:.5f}' for v in comp.mean(axis=0)))
    print('negative covariance sites', sum(v < -1e-12 for v in comp[:,2]))


if __name__ == '__main__':
    report(sys.argv[1])

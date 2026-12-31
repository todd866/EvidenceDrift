"""Paired null experiment for searching over missing-trial inclusion only."""
from itertools import combinations, product
from pathlib import Path
import sys
import numpy as np
from order import DRUGS, dl, extract, hashlib, openpyxl
from order_noise import policies


def pool(y, se):
    w = 1/se**2
    m = np.sum(y*w, axis=1, keepdims=True)/w.sum()
    q = np.sum((y-m)**2*w, axis=1)
    tau2 = np.maximum(0, (q-len(se)+1)/(w.sum()-(w*w).sum()/w.sum()))
    v = 1/(se**2+tau2[:,None])
    return np.sum(v*y, axis=1)/v.sum(axis=1), 1/v.sum(axis=1)


def plans(keys, journal):
    result = {}
    for d in DRUGS:
        base = [i for i,k in enumerate(keys) if k[0]==d and k in journal]
        missing = [i for i,k in enumerate(keys) if k[0]==d and k not in journal]
        result[d] = [base+[i for i,b in zip(missing,bits) if b]
                     for bits in product((0,1),repeat=len(missing))]
    return result


def statistics(y, se, variants):
    scores = {d:[pool(y[:,ix],se[ix]) for ix in sets] for d,sets in variants.items()}
    def gap(x,y):
        return abs(x[0]-y[0])/np.sqrt(x[1]+y[1])
    def maximum(a,b):
        return np.maximum.reduce([gap(x,y) for x,y in product(scores[a],scores[b])])
    pairs = list(combinations(DRUGS,2))
    d,v = scores['des'],scores['vil']
    return np.stack([gap(d[0],v[0]),gap(d[-1],v[-1]),maximum('des','vil'),
                     np.maximum.reduce([gap(scores[a][0],scores[b][0]) for a,b in pairs]),
                     np.maximum.reduce([maximum(a,b) for a,b in pairs])])


def design(path):
    if hashlib.sha256(path.read_bytes()).hexdigest() != '1870eef01893ca6386caeed73b05c61a4d200f48cb5049c999d3f6b850680c97':
        raise ValueError('Unexpected S7 version')
    f,j = map(extract,openpyxl.load_workbook(path,read_only=True,data_only=True).worksheets[:2])
    data = policies(f,j)['journal+missing']
    keys = sorted(data)
    y,se = np.array([data[k] for k in keys]).T
    variants = plans(keys,j)
    assert [len(variants[d]) for d in DRUGS] == [2,1,16,1]
    # Compare every observed pool with the independent scalar implementation.
    for sets in variants.values():
        for ix in sets:
            point,low,high,_ = dl([data[keys[i]] for i in ix])
            m,var = pool(y[None,ix],se[ix])
            np.testing.assert_allclose([m[0],var[0]],[point,((high-low)/3.92)**2],rtol=1e-10)
    return keys, y, se, variants


def run(path):
    keys, y, se, variants = design(path)
    obs = statistics(y[None,:],se,variants)[:,0]
    print('observed',obs)
    assert abs(obs[2]-2.16228858)<1e-7 and abs(obs[4]-obs[2])<1e-10
    assert obs[1]<1.96
    print('tau journal_pair complete_pair search_pair journal_six search_six >=observed_search_six')
    for tau in [0,.10,.20]:
        # Reuse normal draws across heterogeneity settings and reuse each estimate
        # across all searches within a replicate. No trial appears in both forms.
        rng = np.random.default_rng(104309)
        counts = np.zeros(6,dtype=int)
        for _ in range(50):
            draws = rng.standard_normal((2000,len(se))) * np.sqrt(se**2+tau**2)
            s = statistics(draws,se,variants)
            assert np.all(s[2]>=s[:2].max(axis=0)) and np.all(s[4]>=s[2:4].max(axis=0))
            counts[:5] += (s>=1.96).sum(axis=1)
            counts[5] += (s[4]>=obs[4]).sum()
        print(tau,*counts)


if __name__ == '__main__':
    run(Path(sys.argv[1]))

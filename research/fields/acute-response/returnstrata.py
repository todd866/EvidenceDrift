"""Aggregate availability checks using the same public extracts as OBSERVED_PATHS."""
import csv
from collections import defaultdict
from hashlib import sha256
from statistics import median
from tempfile import NamedTemporaryFile
from urllib.request import urlopen

import pyreadr
from scipy.stats import fisher_exact


def fetch(url, digest):
    b = urlopen(url, timeout=45).read()
    if sha256(b).hexdigest() != digest:
        raise ValueError('source version changed')
    return b


def datasets():
    # Tuple: active arm, baseline, first scheduled score, final score present.
    root = 'https://vincentarelbundock.github.io/Rdatasets/csv/'
    b = fetch(root+'HSAUR/BtheB.csv',
              '9ea1b564ea515cfa848b628b6cdfa30bc4ab050fa360192e3857017f9a5291f8')
    rows = []
    for r in csv.DictReader(b.decode().splitlines()):
        assert r['treatment'] in ('BtheB','TAU')
        rows.append((r['treatment']=='BtheB', int(r['bdi.pre']),
                     int(r['bdi.2m']) if r['bdi.2m'] else None, bool(r['bdi.8m'])))
    assert len(rows) == 100
    yield 'BDI', rows

    b = fetch(root+'lme4/schizophrenia.csv',
              'fdb213f152e4a43c60cc877687bde02155a23fcbdca239963cf4c2136908e7f2')
    vis, arm = defaultdict(dict), {}
    for r in csv.DictReader(b.decode().splitlines()):
        k,w = r['id'], int(r['Week'])
        assert arm.setdefault(k,r['TxDrug']) == r['TxDrug'] and w not in vis[k]
        vis[k][w] = float(r['imps79'])
    rows = [(arm[k]=='1',v[0],v.get(1),6 in v) for k,v in vis.items() if 0 in v]
    assert len(vis) == 437 and len(rows) == 434
    yield 'IMPS', rows

    b = fetch('https://raw.githubusercontent.com/cran/rbmi/master/data/antidepressant_data.rda',
              'bdad3cc1f86798171d3f069b9ec21e73dff683656eb3dcfd96c16e6c5938c036')
    with NamedTemporaryFile(suffix='.rda') as tmp:
        tmp.write(b)
        tmp.flush()
        df = pyreadr.read_r(tmp.name)['antidepressant_data']
    rows = []
    for _,g in df.groupby('PATIENT'):
        assert g.BASVAL.nunique() == g.THERAPY.nunique() == 1 and g.VISIT.is_unique
        v = {int(i):float(y) for i,y in zip(g.VISIT,g.HAMDTL17) if y==y}
        rows.append((g.THERAPY.iloc[0]=='DRUG',float(g.BASVAL.iloc[0]),v.get(4),7 in v))
    assert len(rows) == 172
    yield 'HAMD', rows


def compare(label, rows):
    counts = [(sum(y for a,_,_,y in rows if a==arm),sum(a==arm for a,*_ in rows))
              for arm in (True,False)]
    if not all(n for x,n in counts):
        print(label,counts)
        return
    (x,n),(y,m) = counts
    print(label,counts,round(100*(x/n-y/m),2),round(fisher_exact([[x,n-x],[y,m-y]]).pvalue,4))


for name, rows in datasets():
    mid = median(b for _,b,_,_ in rows)
    print(name, mid)
    compare('all',rows)
    compare('below', [r for r in rows if r[1]<mid])
    compare('at or above', [r for r in rows if r[1]>=mid])
    compare('lower first', [r for r in rows if r[2] is not None and r[2]<r[1]])
    compare('same or worse', [r for r in rows if r[2] is not None and r[2]>=r[1]])
    print('missing first',sum(r[2] is None for r in rows))

    if name=='BDI':
        for pct in (10,20,30,50):
            print('percent reduction cutoff',pct)
            compare('met', [r for r in rows if r[2] is not None and 100*r[2] <= (100-pct)*r[1]])
            compare('missed', [r for r in rows if r[2] is not None and 100*r[2] > (100-pct)*r[1]])

# Diagnostic standardisation of the month-eight half-score response.
b = fetch('https://vincentarelbundock.github.io/Rdatasets/csv/HSAUR/BtheB.csv',
          '9ea1b564ea515cfa848b628b6cdfa30bc4ab050fa360192e3857017f9a5291f8')
groups = defaultdict(list)
for r in csv.DictReader(b.decode().splitlines()):
    first,final = r['bdi.2m'],r['bdi.8m']
    base = int(r['bdi.pre'])
    assert base > 0 and (first or not final)
    if first:
        groups[r['treatment']].append((base,int(first),int(final) if final else None))

for threshold in (0,10,20,30,50):
    estimates = []
    for arm in ['BtheB','TAU']:
        people = groups[arm]
        strata = defaultdict(list)
        for base,first,final in people:
            passed = (first<base if not threshold else 100*first <= (100-threshold)*base)
            strata[passed].append(None if final is None else int(2*final<=base))
        assert len(strata)==2
        observed = total = expected = 0
        for key,values in strata.items():
            scores = [v for v in values if v is not None]
            expected += len(values)*sum(scores)/len(scores)
            observed += sum(scores)
            total += len(scores)
            if not threshold:
                print(arm,key,'responded, seen, eligible',sum(scores),len(scores),len(values))
        estimates.append((observed/total,expected/len(people)))
    print('threshold, observed gap, standardised gap (pp)',threshold,
          *(round(100*(a-b),2) for a,b in zip(*estimates)))

# Conditional descriptive intervals: independent binomial resampling inside
# each of the four arm-by-stratum cells, fixing observed cell sizes.
import numpy as np
rng = np.random.default_rng(20270101)
for name, rows in datasets():
    mid = median(b for _,b,_,_ in rows)
    for label, sub, is_high in [
        ('severity',rows,lambda r:r[1]>=mid),
        ('early', [r for r in rows if r[2] is not None],lambda r:r[2]<r[1])]:
        point = 0
        draws = np.zeros(50000)
        for arm in (True,False):
            for high in (True,False):
                vals = [r[3] for r in sub if r[0]==arm and is_high(r)==high]
                n = len(vals)
                p = sum(vals)/n
                sign = 1 if high==arm else -1
                point += sign*p
                draws += sign*rng.binomial(n,p,size=len(draws))/n
        print(name,label,round(100*point,2),np.round(100*np.quantile(draws,[.025,.975]),2))

# Unrestricted endpoint missing outcomes across the entire BDI extract.
for x in [0,5,10,15,20,25]:
    possible = [y for y in range(24) if (19+x)*48 <= (12+y)*52]
    print('extra active responses, minimum comparator to erase lead', x, min(possible,default=None))

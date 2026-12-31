"""Decompose sponsor contrasts and report sensitivity to sparse common support."""
import csv
from collections import defaultdict
from fractions import Fraction as F
from pathlib import Path
from scipy.stats import fisher_exact
from full_frame import KEYS,standardized


def partitions(rows):
    return [[r for r in rows if r['industry']==i] for i in (0,1)]


def stages(rows):
    if any(r['numeric_L']>r['results'] or r['both']!=r['numeric_L']*r['numeric_C']
           or r['numeric_C']>r['results'] for r in rows):
        raise ValueError('invalid visibility flags')
    groups=partitions(rows)
    contrasts=[]
    for name,select,event in [('posted',None,'results'),('birth',None,'numeric_L'),
                              ('birth_if_posted','results','numeric_L'),
                              ('birth_if_clinical','numeric_C','both'),
                              ('both',None,'both'),('birth_if_listed','registered_L','numeric_L')]:
        tab=[]
        for g in groups:
            den=[r for r in g if not select or r[select]]
            count=sum(r[event] for r in den)
            tab.append([count,len(den)-count])
        fractions=[F(a,a+b) for a,b in tab]
        contrasts.append(fractions)
        print(name,[(a,a+b) for a,b in tab],round(float(100*(fractions[1]-fractions[0])),3),
              format(fisher_exact(tab).pvalue,'.5g'))
    (a,b),total,(c,d)=contrasts[:3]
    pieces=[(b-a)*(c+d)/2,(d-c)*(a+b)/2]
    if sum(pieces)!=total[1]-total[0]:
        raise ValueError('decomposition failed')
    print('visibility and mix in points',[round(float(x*100),4) for x in pieces])
    return pieces


def overlap(rows):
    cells=defaultdict(list)
    for r in rows:
        cells[tuple(r[k] for k in KEYS)].append(r)
    for cutoff in (1,5,10):
        kept=[g for g in cells.values() if min(map(len,partitions(g)))>=cutoff]
        counts,stats=standardized([r for g in kept for r in g],KEYS)
        if kept:
            weights=[[F(len(g),len(partitions(g)[i])) for g in kept for _ in partitions(g)[i]]
                     for i in (0,1)]
            ess=[round(float(sum(w)**2/sum(t*t for t in w)),1) for w in weights]
            print('minimum per sponsor',cutoff,'strata',len(kept),'counts',counts,'ESS',ess,
                  'birth %',[round(float(t*100),3) for t in stats['numeric_L']])


if __name__=='__main__':
    with Path(__file__).with_name('full_frame.csv').open() as f:
        rows=[{k:int(v) if v in ('0','1') else v for k,v in r.items()} for r in csv.DictReader(f)]
    stages(rows)
    overlap(rows)

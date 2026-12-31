"""Retrospective ordering by recorded publication year. No within-year training."""
from cross import scan,rows,drug,groups,summary
from collections import defaultdict
from statistics import mean
from math import copysign

def panel(mode,control):
    cells=defaultdict(list)
    for r in scan():
        if r['control']!=control or not r['ok']: continue
        x,y=rows[r['i']],rows[r['j']]
        if mode!='all' and not r['clean']: continue
        if mode=='aligned' and not r['aligned']: continue
        if mode=='two' and sum(map(len,groups[r['id']].values()))!=2: continue
        year=x[1]
        if type(year)!=int or y[1]!=year: continue
        pair=tuple(sorted((drug(x),drug(y))))
        sign=1 if drug(x)==pair[0] else -1
        cells[pair,year,r['id']].append((sign*r['a'],sign*r['b']))
    pairs=defaultdict(list)
    for (pair,year,study),v in cells.items():
        pairs[pair].append((year,study,*map(mean,zip(*v))))
    return pairs

def evaluate(mode,control=False):
    out=[]
    for pair,entries in panel(mode,control).items():
        for year,study,a,b in entries:
            history=[v[2:] for v in entries if v[0]<year]
            if not history: continue
            scores=list(map(mean,zip(*history)))
            choices=[0 if abs(v)<1e-12 else int(copysign(1,v)) for v in scores]
            out.append((pair,study,*choices,a,b))
    print(mode,len(out),len(set(v[0] for v in out)),len(set(v[1] for v in out)),
          'discordant picks',sum(v[2]*v[3]<0 for v in out))
    for k in [2,3]:
        for t in [4,5]:
            vals=[v[k]*v[t] for v in out]
            print(k,t,sum(x>0 for x in vals),sum(x<0 for x in vals),sum(x==0 for x in vals),
                  'gain pp vs coin',round(mean(vals)*50,3))
    return out
def resample(out):
    import numpy as np
    blocks=defaultdict(list)
    for pair,study,p,q,a,b in out:
        blocks[pair].append([1,p*a>0,50*p*a,50*p*b,50*q*b,50*(p-q)*b])
    arr=np.array([np.sum(group,axis=0) for group in blocks.values()])
    rng=np.random.default_rng(531)
    sums=arr[rng.integers(len(arr),size=(20000,len(arr)))].sum(axis=1)
    print('pair bootstrap',np.quantile(sums[:,1:]/sums[:,0:1],[.025,.975],axis=0).round(3).tolist())

if __name__=='__main__':
    for control in (False,True):
        for mode in (('all','clean') if control else ('all','clean','aligned','two')):
            print('placebo control',control)
            out=evaluate(mode,control)
            resample(out)
            if mode=='all' and not control:
                assert len(out)==124 and sum(p*a>0 for _,_,p,q,a,b in out)==64
                assert len(set(x[0] for x in out))==44

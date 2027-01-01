"""Public Zenodo trial. Python, curl, pandas, pyreadstat. Aggregate output only."""
from hashlib import sha256
from pathlib import Path
from subprocess import check_output
import sys
from tempfile import TemporaryDirectory
from fractions import Fraction as F
import pandas as pd
import pyreadstat

with TemporaryDirectory() as tmp:
    path=Path(sys.argv[1] if sys.argv[1:] else tmp)/'boulder.sav'
    if not sys.argv[1:]:
        path.write_bytes(check_output(['curl','-fsSL','--max-time','60',
            'https://zenodo.org/api/records/5645184/files/Repository_BPT%20CBT_Rohdaten.sav/content']))
    assert sha256(path.read_bytes()).hexdigest()=='219b8b8ba55f6ec3a687d644f5ce262bd5699efa6cd178e20525d6a8c99aaad7'
    d,m=pyreadstat.read_sav(str(path))
assert m.variable_value_labels['Gruppe_t0t1']=={1:'BPT',2:'CBT'}
from collections import Counter
from itertools import permutations
from math import factorial
import numpy as np

def scores(t,k,n):
    names=[f't{t}{k}{i}' for i in range(1,n+1)]
    if t==4 and k=='phq':
        names[0]='t4sphq1'
    return d[names].to_numpy()

def assignment(matrix):
    # Number of bijections yielding each possible hit count in one stratum.
    size=len(matrix)
    dp={0:Counter({0:1})}
    for row in matrix:
        nxt={}
        for mask,counts in dp.items():
            for j,hit in enumerate(row):
                if mask & (1<<j): continue
                dest=nxt.setdefault(mask|(1<<j),Counter())
                for value,n in counts.items():
                    dest[value+int(hit)]+=n
        dp=nxt
    out=dp[(1<<size)-1]
    assert sum(out.values())==factorial(size)
    return out

def check(start,end,k,step):
    p=scores(end,'phq',9)-scores(start,'phq',9)
    m=scores(end,'sigma_',10)-scores(start,'sigma_',10)
    ok=np.isfinite(p).all(axis=1)&np.isfinite(m).all(axis=1)
    p,m,arm=p[ok],m[ok],d.Gruppe_t0t1.to_numpy()[ok]
    down=(p.sum(1)<0)&(m.sum(1)<0)
    a=np.sign(p[:,[0,1,2,3,4,6,8][:k]])
    z=m[:,[7,0,3,6,4,5,9][:k]]
    b=np.sign(z)*(np.abs(z)>=step)
    def hit(u,v):
        return ((u>0)&(v>0)).any(axis=-1)&((u<0)&(v<0)).any(axis=-1)
    observed=hit(a,b)
    y=observed[down].sum()
    scores_by_map=[int(hit(a[down],b[down][:,order]).sum()) for order in permutations(range(k))]
    print(start,end,k,step,'all',int(observed.sum()),len(a),'improving',y,int(down.sum()),
          'maps >=',sum(v>=y for v in scores_by_map),'of',len(scores_by_map))
    # Exchange MADRS profiles within arm and exact MADRS total change.
    # Include all complete records in each stratum, even when PHQ did not fall.
    dist=Counter({0:1})
    movable=0
    for group,delta in sorted(set(zip(arm,m.sum(1)))):
        ix=(arm==group)&(m.sum(1)==delta)
        if not down[ix].any(): continue
        if ix.sum()>1: movable+=int(down[ix].sum())
        matrix=hit(a[ix,None,:],b[ix][None,:,:]) & down[ix,None]
        ways=assignment(matrix)
        if len(matrix)<=7:
            brute=Counter(sum(int(matrix[i,j]) for i,j in enumerate(order))
                          for order in permutations(range(len(matrix))))
            assert ways==brute
        out=Counter()
        for i,n in dist.items():
            for j,r in ways.items():out[i+j]+=n*r
        dist=out
    denom=sum(dist.values())
    assert dist[int(y)]>0
    print('movable',movable,'expected',round(sum(i*n for i,n in dist.items())/denom,3),
          'share >= observed',sum(n for i,n in dist.items() if i>=y)/denom)

for start,end in [(1,4),(0,1)]:
    for k,step in [(7,1),(6,1),(7,2)]:
        check(start,end,k,step)

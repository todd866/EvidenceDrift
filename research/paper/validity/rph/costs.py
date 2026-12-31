"""Synthetic witnesses only. No patient rows read, stored or emitted."""
from collections import Counter
from statistics import quantiles
import numpy as np
from scipy.optimize import Bounds, LinearConstraint, milp

# Lensen et al. Table II in publication order. Used, paid extra.
DATA=[[692,681],[422,397],[397,390],[377,272],[366,324],[358,98],[341,203],[339,319],[334,302],[264,192],[204,150],[180,133],[120,54],[125,116],[97,71],[88,43],[86,67],[53,47],[49,23],[32,21],[29,22],[23,8],[18,14],[9,7]]
KEYS='acupuncture pgta herbal heparin aspirin time glue melatonin steroid scratch androgen growth hatch lipid picsi imsi lipiodol era gmcsf activation viagra spindle ivig prp'.split()
CORE=set('steroid scratch hatch lipid era ivig'.split())
PAYERS=1127
# One candidate use histogram. 126 of the singletons have no paid category.
HIST={1:174,2:300,5:300,7:231,8:121,18:1}


def split_rows(n,d,mandatory,x):
    """Decompose stratum counts into n rows with d distinct items each.

    Take one from every saturated column. Reserve a required payment on
    this row and leave one for every remaining row. Each column permits
    a paid or other entry, never both on the same row.
    """
    while n:
        states={(0,0):()}
        for i,(u,p) in enumerate(x):
            opts=([0] if u+p<n else [])+([1] if u else [])+([2] if p else [])
            states={(j+int(v>0),k+int(v==2 and i in mandatory)):row+(v,)
                    for (j,k),row in states.items() for v in opts if j+int(v>0)<=d}
        budget=sum(x[i,1] for i in mandatory)
        row=next((r for (j,k),r in states.items() if j==d and
                  (not mandatory or 1<=k<=budget-n+1)),None)
        if row is None:
            raise ValueError('cannot disaggregate')
        for i,v in enumerate(row):
            if v:
                x[i,v-1]-=1
        yield row
        n-=1
    if x.any():
        raise ValueError('unallocated')


def witness(keys,target):
    yes={KEYS.index(k) for k in keys}
    no=set(range(len(KEYS)))-yes
    groups=[(1,None)]+[(d,t) for d in HIST for t in (False,True)]
    # variables for each group size, then counts of other and paid uses
    g=len(groups)
    ids=np.arange(g,g+g*len(KEYS)*2).reshape(g,len(KEYS),2)
    constraints=[]
    def add(indices,lo,hi,sub=None):
        v=np.zeros(ids.size+g)
        v[np.asarray(indices).flatten()]=1
        if sub:
            v[sub[0]]-=sub[1]
        constraints.append((v,lo,hi))
    add([0],126,126)
    for j,(d,c) in enumerate(HIST.items()):
        add([1+2*j,2+2*j],c,c)
    add([k for k,(_,t) in enumerate(groups) if t],target,target)
    for i,(u,p) in enumerate(DATA):
        add(ids[:,i,0],u-p,u-p)
        add(ids[:,i,1],p,p)
    for k,(d,t) in enumerate(groups):
        add(ids[k],0,0,(k,d))
        for col in ids[k]:
            add(col,-np.inf,0,(k,1))
        if t is None:
            add(ids[k,:,1],0,0)
        else:
            if not t:
                add(ids[k,list(yes),1],0,0)
            add(ids[k,list(yes if t else no),1],0,np.inf,(k,1))
    A,l,h=zip(*constraints)
    result=milp(np.zeros(ids.size+g),integrality=1,bounds=Bounds(0,PAYERS),
                constraints=LinearConstraint(np.array(A),l,h),options={'time_limit':30})
    if not result.success:
        raise ValueError(result.message)
    vals=np.rint(result.x).astype(int)
    rows=[(0,)*len(KEYS)]*274
    for k,(d,t) in enumerate(groups):
        mandatory=set() if t is None else yes if t else no
        rows.extend(split_rows(vals[k],d,mandatory,vals[ids[k]]))
    verify(rows,keys,target)
    return rows


def verify(rows,keys,target):
    if len(rows)!=1527 or any(len(r)!=len(KEYS) or set(r)-{0,1,2} for r in rows):
        raise ValueError('frame')
    if [[len(rows)-c.count(0),c.count(2)] for c in zip(*rows)]!=DATA:
        raise ValueError('margins')
    deg=[len(r)-r.count(0) for r in rows]
    if (deg.count(0)!=274 or max(deg)!=18 or quantiles(deg,n=4)!=[1,2,5]
        or quantiles(deg,n=4,method='inclusive')!=[1,2,5]):
        raise ValueError('distribution')
    if sum(2 in r for r in rows)!=PAYERS:
        raise ValueError('payer count')
    if sum(any(r[KEYS.index(k)]==2 for k in keys) for r in rows)!=target:
        raise ValueError('union')


if __name__=='__main__':
    for keys in (CORE, CORE|{'pgta'}):
        p=[DATA[KEYS.index(k)][1] for k in keys]
        for n in (max(p),min(PAYERS,sum(p))):
            rows=witness(keys,n)
            print(len(keys),n,Counter(len(r)-r.count(0) for r in rows),
                  'possible overlap with 320',max(0,n+320-PAYERS),min(n,320))

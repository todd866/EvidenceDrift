"""Screen V2 of doi:10.17632/83rthbp8ys.2, preserving missing and fractional data."""
from collections import defaultdict
from hashlib import sha256
from io import BytesIO
from pathlib import Path
from sys import argv
from urllib.request import urlopen
from zipfile import ZipFile
from openpyxl import load_workbook

if len(argv)>1:
    buf=Path(argv[1]).read_bytes()
else:
    with urlopen('https://data.mendeley.com/public-api/zip/83rthbp8ys/download/2',timeout=60) as res:
        with ZipFile(BytesIO(res.read())) as z:
            name,=[f for f in z.namelist() if f.endswith('.xlsx')]
            buf=z.read(name)
assert sha256(buf).hexdigest()=='16743cadb138a9fe35561c49c6c32aee382d236a49ae5063cce5385707c00afc'
sheet=load_workbook(BytesIO(buf),read_only=True,data_only=True)['DATA']
raw=list(sheet.values)
assert raw[2][11:13]==('Dropouts_total','Dropouts_sideeffects')
rows={i:r for i,r in enumerate(raw,1) if i>=4 and r[0]}
groups=defaultdict(dict)
for i,r in rows.items():
    groups[r[0]].setdefault(r[2],[]).append(i)


from collections import Counter
from fractions import Fraction as F
import numpy as np

def name(r):
    return r[2].split()[0].lower()

audit=Counter()
pairs=defaultdict(list)
for key,g in groups.items():
    rs=[rows[i] for ids in g.values() for i in ids]
    drugs=tuple(sorted(set(map(name,rs))))
    if 'placebo' in drugs: continue
    audit['no placebo']+=1
    if len(drugs)!=2:
        audit['not two drugs']+=1
        continue
    if any(not isinstance(r[j],(int,float)) for r in rs for j in (3,11,12)):
        audit['missing']+=1
        continue
    if any(not 0<=r[12]<=r[11]<=r[3] for r in rs):
        audit['inconsistent']+=1
        print('inconsistent',key)
        continue
    if any(int(r[j])!=r[j] for r in rs for j in (3,11,12)):
        audit['fractional']+=1
        continue
    def counts(d):
        return tuple(int(sum(r[j] for r in rs if name(r)==d)) for j in (3,11,12))
    a,b=map(counts,drugs)
    assert min(a[0],b[0])>0
    pairs[drugs].append((key,a,b,rs[0][1]))
    audit['included']+=1
print(audit,len(pairs),Counter(map(len,pairs.values())))

from statistics import mean

def gap(row):
    _,a,b,_=row
    return tuple(F(a[k],a[0])-F(b[k],b[0]) for k in (1,2))

def lower(x):
    return F(1,2) if x==0 else F(int(x<0))

def evaluate(mode):
    diffs=defaultdict(list)
    for pair,studies in pairs.items():
        for row in studies:
            train=[r for r in studies if r!=row and (mode=='leave-out' or
                (type(r[3])==type(row[3])==int and r[3]<row[3]))]
            if not train: continue
            x,y=map(mean,zip(*map(gap,train)))
            d=lower(x)-lower(y)
            t,s=gap(row)
            diffs[pair].append((abs(d),100*d*t,100*d*s))
    def avg(rr):
        return [round(float(mean(z)),4) for z in zip(*rr)]
    allrows=sum(diffs.values(),[])
    changed=[r for r in allrows if r[0]]
    print(mode,len(diffs),len(allrows),len(changed),'changes (half for ties),total,side',
          avg(allrows),avg(changed),'equal pair',avg([tuple(map(mean,zip(*v))) for v in diffs.values()]))
    print('fully changed',sum(r[0]==1 for r in changed))
    rng=np.random.default_rng(241)
    sums=np.array([[len(v),float(sum(r[1] for r in v)),float(sum(r[2] for r in v))]
                   for v in diffs.values()])
    sample=sums[rng.integers(len(sums),size=(10000,len(sums)))].sum(axis=1)
    print('pair resampling',np.quantile(sample[:,1:]/sample[:,:1],[.025,.975],axis=0))

def assign(n,t,s,m,u,v,rng):
    # Uniform split of fixed study margins into arms under exchangeability.
    first=rng.hypergeometric(s+v,n+m-s-v,n,20000)
    rest=rng.hypergeometric(t+u-s-v,n+m-t-u,n-first)
    return (first+rest)*(n+m)-(t+u)*n,first*(n+m)-(s+v)*n

def diagnostic():
    rng=np.random.default_rng(194)
    reason=np.random.default_rng(137)
    conditional=np.zeros(20000,dtype=int)
    thresholds=(0,2,5)
    sims=np.zeros((3,20000),dtype=int)
    obs=Counter()
    for pair,studies in pairs.items():
        for row in studies:
            key,(n,t,s),(m,u,v),year=row
            x,y=gap(row)
            obs['tie' if x*y==0 else 'opposed' if x*y<0 else 'same']+=1
            # Keep side-effect, remaining exit and completion totals fixed.
            total,side=assign(n,t,s,m,u,v,rng)
            if t+u:
                j=reason.hypergeometric(s+v,t+u-s-v,t,20000)
                conditional+=((t*m-u*n)*(j*m-(s+v-j)*n)<0)
            for i,k in enumerate(thresholds):
                obs[k]+=int(x*y<0 and min(abs(x),abs(y))*100>k)
                sims[i]+=((total*side<0)&(np.minimum(abs(total),abs(side))*100>k*n*m))
            if x*y<0 and min(abs(x),abs(y))*100>5: print('large',pair,row)
    assert obs["opposed"]==37 and audit["included"]==167
    print("conditional",conditional.mean(),np.quantile(conditional,[.025,.975]))
    print(obs)
    for k,a in zip(thresholds,sims):
        print(k,a.mean(),np.quantile(a,[.025,.975]),(1+sum(a>=obs[k]))/(1+len(a)))
diagnostic()
evaluate('leave-out')
evaluate('earlier')

def exact_opposition(n,t,s,m,u,v):
    # Alternative enumeration: choose s+v flagged positions among t+u exits.
    from math import comb
    return F(sum(comb(t,i)*comb(u,s+v-i)
                 for i in range(max(0,s+v-u),min(t,s+v)+1)
                 if i*m>(s+v-i)*n),comb(t+u,s+v))

def placebo():
    probabilities=[]
    rng=np.random.default_rng(812)
    obs=Counter()
    unconditional=np.zeros(20000,dtype=int)
    sharp=np.random.default_rng(519)
    draws=np.zeros((5,20000),dtype=int)
    for key,g in groups.items():
        rs=[rows[i] for ids in g.values() for i in ids]
        if not any(name(r)=='placebo' for r in rs): continue
        if any(not isinstance(r[j],(int,float)) for r in rs for j in (3,11,12)): continue
        if any(int(r[j])!=r[j] for r in rs for j in (3,11,12)):
            print('fractional',key)
            continue
        assert all(0<=r[12]<=r[11]<=r[3] for r in rs)
        def group(is_p):
            return tuple(int(sum(r[j] for r in rs if (name(r)=='placebo')==is_p)) for j in (3,11,12))
        (n,t,s),(m,u,v)=group(False),group(True)
        if t*m<u*n: probabilities.append(exact_opposition(n,t,s,m,u,v))
        obs['eligible']+=1
        obs['single active']+=len(rs)==2
        obs['fav']+=int(t*m<u*n)
        obs['opposed']+=int(t*m<u*n and s*m>v*n)
        obs['reverse']+=int(t*m>u*n and s*m<v*n)
        obs['single opposed']+=int(len(rs)==2 and t*m<u*n and s*m>v*n)
        # Randomize the reason among people who left, preserving actual
        # arm totals and the study-wide reason mix. This permits a retention effect.
        total,side=assign(n,t,s,m,u,v,sharp)
        unconditional+=(total<0)&(side>0)
        if t+u==0: continue
        j=rng.hypergeometric(s+v,t+u-s-v,t,20000)
        delta=j*m-(s+v-j)*n
        draws[0]+=(delta>0)&(t*m<u*n)
        draws[1]+=(delta<0)&(t*m>u*n)
        draws[2]+=(delta>0)&(t*m<u*n)&(len(rs)==2)
        for i,k in enumerate((2,5),3):
            fav=(u*n-t*m)*100>k*n*m
            obs[k]+=int(fav and (s*m-v*n)*100>k*n*m)
            draws[i]+=fav&(delta*100>k*n*m)
    assert (obs["eligible"],obs["opposed"],obs["reverse"])==(246,88,5)
    mass=np.array([1.])
    for p in probabilities:
        mass=np.convolve(mass,[float(1-p),float(p)])
    assert abs(float(sum(probabilities))-draws[0].mean())<0.2
    print('analytic mean and central range',float(sum(probabilities)),np.searchsorted(mass.cumsum(),[.025,.975]))
    print("unconditional",unconditional.mean(),np.quantile(unconditional,[.025,.975]))
    print(obs)
    for label,a in zip(('opposed','reverse','single opposed',2,5),draws):
        print(label,a.mean(),np.quantile(a,[.025,.975]),sum(a>=obs[label]))
placebo()

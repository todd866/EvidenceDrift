"""Enumerate the coverage contrast on the frozen public trial summaries."""
from itertools import combinations
from pathlib import Path
import hashlib,math,openpyxl
import numpy as np
from turner import extract,dl

def effects(z):
    # First dimension indexes sets. NaN padding for resampled subsets.
    g=z[:,:,0]
    w=1/z[:,:,1]**2
    k=np.isfinite(g).sum(1)
    assert np.all(k>1)
    def total(x):return np.nansum(x,axis=1)
    def mean(w):return total(w*g)/total(w)
    fixed=mean(w)
    q=total(w*(g-fixed[:,None])**2)
    tau=np.maximum(0,(q-k+1)/(total(w)-total(w*w)/total(w)))
    random=mean(1/(1/w+tau[:,None]))
    return np.column_stack([random,np.nanmean(g,axis=1),fixed])

def audit(f,j,fn,jn):
    omitted={('des','223')}|{('vil',str(i)) for i in range(245,249)}
    represented=(set(j)-{('des','309&317')})|{('des','309'),('des','317')}
    assert len(f)==29 and len(j)==23 and set(f)-omitted==represented
    assert set(fn)==set(jn) and len(fn)==12
    keys=sorted(f)
    drugs=sorted({d for d,_ in keys})
    groups={d:[i for i,k in enumerate(keys) if k[0]==d] for d in drugs}
    x=np.array([f[k] for k in keys])
    keep=np.array([k in represented for k in keys])
    base=effects(x[None])[0]
    obs=effects(x[keep][None])[0]-base
    assert abs(dl(list(f.values()))[0]-base[0])<1e-12
    print('methods random equal fixed')
    print('base',base,'shift',obs)
    mix=0
    def pool(v,d,mask,represented_only=False):
        subset=[a for k,a in v.items() if (k[0]==d)==mask and (not represented_only or k in represented)]
        return dl(subset)[0]
    print('drug n represented FDA represented_FDA journal equal_FDA equal_represented')
    for d,idx in groups.items():
        a=x[idx,0]
        b=a[keep[idx]]
        mix+=len(b)*a.mean()/keep.sum()
        print(d,len(a),len(b),*[round(float(v),6) for v in (pool(f,d,True),pool(f,d,True,True),pool(j,d,True),a.mean(),b.mean())])
    print('equal mix and within',mix-base[1],base[1]+obs[1]-mix)
    print('omit drug coverage_shift total_shift')
    for d in drugs:
        b=pool(f,d,False)
        print(d,round(pool(f,d,False,True)-b,6),round(pool(j,d,False)-b,6))
    print('narrow FDA journal',dl(list(fn.values()))[0],dl(list(jn.values()))[0])
    subsets=np.array(list(combinations(range(len(keys)),int(keep.sum()))),dtype=np.int16)
    assert len(subsets)==math.comb(29,5)
    eligible=np.ones(len(subsets),dtype=bool)
    for idx in groups.values():
        eligible &= (np.isin(subsets,idx).sum(1)==keep[idx].sum())
    assert eligible.sum()==9*15
    shifts=np.vstack([effects(x[ids])-base for ids in np.array_split(subsets,32)])
    print('set method n at_least at_most mean min p025 p975 max')
    for name,z in [('any',shifts),('same_mix',shifts[eligible])]:
        for i,t in enumerate(['random','equal','fixed']):
            v=z[:,i]
            print(name,t,len(v),np.sum(v>=obs[i]-1e-12),np.sum(v<=obs[i]+1e-12),
                  *[round(float(u),7) for u in (v.mean(),*np.quantile(v,[0,.025,.975,1]))])
    rng=np.random.default_rng(261228)
    ids=np.hstack([rng.choice(idx,(20000,len(idx))) for idx in groups.values()])
    assert all(np.isin(ids[:,idx],idx).all() for idx in groups.values())
    z=x[ids]
    a=effects(z)[:,0]
    z[~keep[ids]]=np.nan
    missing=sum(~np.isfinite(z[:,idx,0]).any(axis=1) for idx in groups.values())
    print('resamples any drug absent',len(z),np.sum(missing>0))
    print('bootstrap 2.5 50 97.5',np.quantile(effects(z)[:,0]-a,[.025,.5,.975]))

if __name__=='__main__':
    src=Path('turner.xlsx')
    assert hashlib.sha256(src.read_bytes()).hexdigest()=='1870eef01893ca6386caeed73b05c61a4d200f48cb5049c999d3f6b850680c97'
    audit(*map(extract,openpyxl.load_workbook(src,read_only=True,data_only=True)))

"""Aggregate diagnostics on two public trial extracts. Python 3.12, NumPy, SciPy, pandas and pyreadr."""
from collections import defaultdict
import pyreadr
from tempfile import NamedTemporaryFile
import csv
from hashlib import sha256
from itertools import combinations, product
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
from urllib.request import urlopen


def source(path, digest):
    url = 'https://vincentarelbundock.github.io/Rdatasets/csv/' + path + '.csv'
    data = urlopen(url, timeout=45).read()
    if sha256(data).hexdigest() != digest:
        raise ValueError('source changed')
    return csv.DictReader(data.decode().splitlines())


def trials():
    groups = [[], []]
    for r in source('HSAUR/BtheB','9ea1b564ea515cfa848b628b6cdfa30bc4ab050fa360192e3857017f9a5291f8'):
        b = int(r['bdi.pre'])
        if b>0:
            groups[['BtheB','TAU'].index(r['treatment'])].append([
                int(2*int(y)<=b) if (y:=r[f'bdi.{m}m']) else -1 for m in (2,4,6,8)])
    yield 'BtheB',groups
    records = defaultdict(dict)
    arm = {}
    for r in source('lme4/schizophrenia','fdb213f152e4a43c60cc877687bde02155a23fcbdca239963cf4c2136908e7f2'):
        k,w = r['id'],int(r['Week'])
        group = ['1','0'].index(r['TxDrug'])
        assert arm.setdefault(k,group)==group and w not in records[k]
        records[k][w] = round(10*float(r['imps79']))
    assert len(records)==437
    for change in [20,10]:
        groups = [[],[]]
        for k,vis in records.items():
            if 0 in vis:
                groups[arm[k]].append([int(vis[0]-vis[w]>=change) if w in vis else -1 for w in (1,3,6)])
        yield 'IMPS '+str(change//10),groups


    url='https://raw.githubusercontent.com/cran/rbmi/master/data/antidepressant_data.rda'
    raw=urlopen(url,timeout=45).read()
    assert sha256(raw).hexdigest()=='bdad3cc1f86798171d3f069b9ec21e73dff683656eb3dcfd96c16e6c5938c036'
    with NamedTemporaryFile(suffix='.rda') as tmp:
        tmp.write(raw)
        tmp.flush()
        data=pyreadr.read_r(tmp.name)['antidepressant_data']
    groups=[[],[]]
    for _,rows in data.groupby('PATIENT'):
        assert rows.BASVAL.nunique()==rows.THERAPY.nunique()==1
        assert rows.VISIT.is_unique and (rows.BASVAL>0).all()
        assert (rows.HAMDTL17-rows.BASVAL==rows.CHANGE).all()
        visits={int(v):int(2*h<=b) for v,h,b in zip(rows.VISIT,rows.HAMDTL17,rows.BASVAL)}
        groups[['DRUG','PLACEBO'].index(rows.THERAPY.iloc[0])].append([visits.get(i,-1) for i in (4,5,6,7)])
    yield 'masked HAMD17',groups
    # Exploratory matched comparison on the same people with ratings at both visits.
    def paired(group):
        pairs=[]
        final=[]
        for _,person in data[data.THERAPY==group].groupby('PATIENT'):
            rows=person[person.VISIT.astype(int).isin([6,7])].sort_values('VISIT')
            if len(person)==4 and rows.PGIIMP.notna().sum()==2:
                h=(2*rows.HAMDTL17<=rows.BASVAL).to_numpy()
                g=(rows.PGIIMP<=2).to_numpy()
                final.append((h[-1],rows.PGIIMP.iloc[-1]))
                pairs.append([h[-1],g[-1],h.all(),g.all()])
        print(group,'PGI successes and overlap for cutoffs 1,2,3',
              [(sum(int(g<=j) for h,g in final),sum(int(h and g<=j) for h,g in final)) for j in (1,2,3)])
        return np.array(pairs,dtype=int)
    paired_arms=[paired(g) for g in ('DRUG','PLACEBO')]
    for z in paired_arms:
        print('matched n, final H/G, both H/G',len(z),z.sum(axis=0))
    pooled=np.vstack(paired_arms)
    for i in [0,2]:
        print('pooled 00 01 10 11',np.bincount(2*pooled[:,i]+pooled[:,i+1],minlength=4))
    rng=np.random.default_rng(172)
    def boot(z):
        return z[rng.integers(len(z),size=(20000,len(z)))].mean(axis=1)
    x,y=paired_arms
    print('matched pp',np.round(100*(x.mean(axis=0)-y.mean(axis=0)),2))
    d=boot(x)-boot(y)
    print('bootstrap G minus H contrasts',np.round(100*np.quantile(d[:,1::2]-d[:,::2],[.025,.975],axis=0),2))


def limits(x,order):
    # Joint counts of binary responses only. No conditioning on baseline scores.
    n,k=x.shape
    states=np.array(list(product([0,1],repeat=k)))
    def margins(z):
        return np.array([z[:,cols].prod(axis=1) for j in range(order+1)
                         for cols in combinations(range(k),j)])
    a,b=margins(states),margins(x).sum(axis=1)
    ans=[]
    for sign in (1,-1):
        res=milp(sign*a[0]*np.all(states,axis=1), integrality=1,
                 bounds=Bounds(0,n), constraints=LinearConstraint(a,b,b),
                 options={'mip_rel_gap':0.0})
        assert res.success
        v=np.rint(res.x).astype(int)
        assert min(v)>=0 and np.array_equal(a@v,b)
        ans.append(int(v[-1]))
    if order==k-1:
        # All proper margins fix differences up to a signed alternating table.
        from collections import Counter
        cells=Counter(tuple(row) for row in x)
        minima=[min(cells[tuple(row)] for row in states if (k-sum(row))%2==p) for p in (0,1)]
        observed=cells[(1,)*k]
        assert ans==[observed-minima[0],observed+minima[1]]
    return ans


def analyze(rows):
    full=np.array(rows)
    x=full[(full>=0).all(axis=1)]
    n,k=x.shape
    result=np.stack([x[:,-1],x[:,-2:].min(axis=1),x.min(axis=1)],axis=1)
    single=limits(x,1)
    counts=x.sum(axis=0)
    assert single==[max(0,sum(counts)-(k-1)*n),min(counts)]
    pair=limits(x,2)
    assert single[0]<=pair[0]<=sum(result[:,2])<=pair[1]<=single[1]
    # Unknown visits can be filled either way. Any recorded failure rules out all-visit success.
    missing=[np.sum((full==1).all(axis=1)),np.sum((full!=0).all(axis=1))]
    print('baseline, complete, per visit, last two, all',len(full),n,counts,result[:,1:].sum(axis=0))
    print('single, pairs, missing',single,pair,list(map(int,missing)))
    bounds=np.array([np.array(single)/n,np.array(pair)/n,np.array(missing)/len(full)])
    late=sum(r[-1]==1 and r[0]==0 and (np.diff(r)>=0).all() for r in x)
    interrupted=sum(r[-1]==1 and (np.diff(r)<0).any() for r in x)
    assert late+interrupted+sum(result[:,2])==sum(result[:,0])
    higher=limits(x,k-1)
    assert pair[0]<=higher[0]<=sum(result[:,2])<=higher[1]<=pair[1]
    print('late uninterrupted, interrupted, all-but-one bounds',int(late),int(interrupted),higher)
    return result,bounds,np.prod(x.mean(axis=0))


def run():
    rng=np.random.default_rng(1603)
    for name,groups in trials():
        print(name)
        (a,la,pa),(b,lb,pb)=map(analyze,groups)
        def draw(x):
            return x[rng.integers(len(x),size=(20000,len(x)))].mean(axis=1)
        d=a.mean(axis=0)-b.mean(axis=0)
        sampled=draw(a)-draw(b)
        contrasts=np.column_stack([sampled,sampled[:,2]-sampled[:,0]])
        print('pp final, last two, all, all minus final',np.round(100*np.r_[d,d[2]-d[0]],2))
        print('bootstrap',np.round(100*np.quantile(contrasts,[.025,.975],axis=0),2))
        print('independence rates and contrast',np.round(100*np.array([pa,pb,pa-pb]),2))
        print('pp bounds single, pairs, missing',np.round(100*(la-lb[:,::-1]),2))


if __name__=='__main__':
    run()

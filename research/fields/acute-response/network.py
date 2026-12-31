"""Chronological aggregate network diagnostic. Never train on the target year."""
from transfer import panel
from cross import rows,groups,drug,reported,binary
from collections import defaultdict
from statistics import mean
import numpy as np

def trials():
    for study,g in groups.items():
        arms=defaultdict(lambda:[0,0])
        years=set()
        for ids in g.values():
            for i in ids:
                x=rows[i]
                years.add(x[1])
                if type(x[4]) not in (int,float): continue
                z=arms[drug(x)]
                z[0]+=x[3]
                z[1]+=x[4]
        assert len(years)==1
        if len(arms)>1: yield study,years.pop(),dict(arms)

def fit(history,kind='full',tau=.25):
    # Weighted least squares with trial intercepts projected out.
    labels=sorted({d for _,_,arms in history for d in arms})
    idx={d:i for i,d in enumerate(labels)}
    L=np.zeros((len(idx),len(idx)))
    b=np.zeros(len(idx))
    for _,_,arms in history:
        if kind=='active' and 'placebo' in arms:continue
        if kind=='placebo' and 'placebo' not in arms:continue
        ix=[idx[d] for d in arms]
        n,r=np.array(list(arms.values())).T
        adjust=.5 if np.any((r==0)|(n==r)) else 0
        e,f=r+adjust,n-r+adjust
        w=1/(1/e+1/f+tau**2/2)
        M=np.diag(w)-np.outer(w,w)/w.sum()
        L[np.ix_(ix,ix)]+=M
        b[ix]+=M@np.log(e/f)
    inv=np.linalg.pinv(L,hermitian=True)
    coef=inv@b
    residual=np.eye(len(idx))-L@inv
    def contrast(pair):
        if any(d not in idx for d in pair):return None
        i,j=map(idx.get,pair)
        if not np.allclose(residual[:,i],residual[:,j],atol=1e-7):return None
        return coef[i]-coef[j]
    return contrast

def sign(x):return 0 if abs(x)<1e-10 else 1 if x>0 else -1

def forecast(control=False):
    eligible=list(trials())
    dated=[t for t in eligible if type(t[1])==int]
    tests=panel('all',control)
    cache={}
    for pair,entries in tests.items():
        for year,s,a,b in entries:
            history=[r for r in dated if r[1]<year]
            past=[r[2] for r in entries if r[0]<year]
            if not past:continue
            assert all(t[0]!=s for t in history)
            if year not in cache:
                cache[year]={k:fit(history,k) for k in ('full','active','placebo')}
                cache[year]['fixed']=fit(history,tau=0)
            choice={'direct':sign(mean(past))}
            for k,fn in cache[year].items():
                v=fn(pair)
                if v is not None:choice[k]=sign(v)
            linked=[(sid,yr,{d:arms[d] for d in pair}) for sid,yr,arms in history if all(d in arms for d in pair)]
            choice["matched"]=sign(fit(linked)(pair))
            indirect=[t for t in history if not all(d in t[2] for d in pair)]
            estimate=fit(indirect)(pair)
            if estimate is not None:choice["indirect"]=sign(estimate)
            first=[min(t[1] for t in history if d in t[2]) for d in pair]
            choice['later-entry']=sign(first[0]-first[1])
            order=[drug(rows[i]) for i in sorted(i for ids in groups[s].values() for i in ids)]
            choice['sheet-order']=sign(order.index(pair[1])-order.index(pair[0]))
            if control:choice['drug']=1 if pair[1]=='placebo' else -1
            yield pair,s,a,b,choice

def report(rs,key):
    cells=defaultdict(list)
    for pair,s,a,b,c in rs:
        if key not in c:continue
        k=c[key]
        cells[pair].append([1,k*a>0,k*a==0,50*k*a,50*k*b,50*(k-c['direct'])*a,k!=c['direct']])
    if not cells:return
    arr=np.array([np.sum(group,axis=0) for group in cells.values()])
    rng=np.random.default_rng(534)
    bs=arr[rng.integers(len(arr),size=(20000,len(arr)))].sum(axis=1)
    ci=np.quantile(bs[:,[3,5]]/bs[:,0:1],[.025,.975],axis=0)
    n,win,tie,g,h,d,change=arr.sum(axis=0)
    print(key,int(n),int(win),int(tie),int(change),np.round([g/n,h/n,d/n],3).tolist(),ci.round(3).tolist())

if __name__=='__main__':
    for control in [False,True]:
        rs=list(forecast(control))
        assert len(rs)==(212 if control else 124)
        assert all('full' in r[4] for r in rs)
        print('placebo',control)
        for k in ('direct','matched','indirect','full','fixed','placebo','active','later-entry','sheet-order','drug'):report(rs,k)
        if control:
            assert all(c['drug']==c['full']==c['direct'] for _,_,a,b,c in rs)
        else:
            for base in ('matched','direct','indirect'):
                blocks=defaultdict(list)
                for pair,s,a,b,c in rs:
                    if base not in c: continue
                    k=c['full']
                    j=c[base]
                    blocks[pair].append([1,k*a>0,j*a>0,k!=j,50*(k-j)*a,50*(k-j)*b])
                arr=np.array([np.sum(group,axis=0) for group in blocks.values()])
                rng=np.random.default_rng(534)
                bs=arr[rng.integers(len(arr),size=(20000,len(arr)))].sum(axis=1)
                print('paired',base,arr.sum(axis=0)[:4].astype(int).tolist(),
                    (arr.sum(axis=0)[4:]/arr[:,0].sum()).round(4).tolist(),
                    np.quantile(bs[:,4:]/bs[:,0:1],[.025,.975],axis=0).round(3).tolist())
            wins=[abs(a) for pair,s,a,b,c in rs if c['full']!=c['matched'] and c['full']*a>0]
            losses=[abs(a) for pair,s,a,b,c in rs if c['full']!=c['matched'] and c['full']*a<0]
            print("switch margins",len(wins),mean(wins),len(losses),mean(losses))
            assert (len(wins),len(losses))==(14,8)
            weights=[]
            for pair,s,a,b,c in rs:
                n=sum(rows[i][3] for ix in groups[s].values() for i in ix if drug(rows[i]) in pair)
                weights.append((n,50*(c['full']-c['matched'])*a))
            print("weighted",sum(n*d for n,d in weights)/sum(n for n,d in weights))
            leave=np.array([mean(50*(c['full']-c['matched'])*a
                for p,s,a,b,c in rs if p!=excluded) for excluded in {v[0] for v in rs}])
            print("leave one pair range",min(leave),max(leave))

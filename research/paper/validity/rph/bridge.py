"""Paired reconstruction of two evidence syntheses using the same six studies."""
from itertools import product
from math import exp,log,sqrt
from scipy.optimize import minimize_scalar
from scipy.stats import t,norm
from horizon import LIVE
from cfas import effect,pool

# Table 4, Neha et al. Independent of the CFAS transcription in horizon.
SJ = ((21,80,25,79),(57,495,41,464),(50,118,47,118),(30,85,27,85),
      (67,186,62,219),(333,952,162,476),(121,306,92,285),
      (242,448,195,454),(1117,2185,1097,2191))
MATCH = (6,2,1,5,4,7)


def data(drop,add,strategy):
    # CFAS order. Ho is the fourth row. Each trial occurs at most once.
    r=list(LIVE[:6] if drop else LIVE)
    if strategy:
        r[3]=SJ[5]
    if add:
        r.extend(SJ[i] for i in (0,3,8))
    return tuple(r)


def fit(rows,rr,reml,modified):
    if rr:
        yv=[(log(a/n)-log(b/m),1/a-1/n+1/b-1/m) for a,n,b,m in rows]
    else:
        yv=[effect(r) for r in rows]
    df=len(rows)-1

    def stats(tau2):
        w=[1/(v+tau2) for _,v in yv]
        b=sum(u*y for u,(y,_) in zip(w,yv))/sum(w)
        q=sum(u*(y-b)**2 for u,(y,_) in zip(w,yv))
        return b,q,sum(w),log(sum(w))-sum(map(log,w))+q

    if reml:
        sol=minimize_scalar(lambda x:stats(x)[3],bounds=(0,5),method="bounded",
                            options={"xatol":1e-12})
        if not sol.success or sol.x>4.999:
            raise ValueError("check REML domain")
        tau2=0 if stats(0)[3]<=sol.fun else sol.x
    elif rr:
        _,q,w,_=stats(0)
        tau2=max(0,(q-df)/(w-sum(1/v**2 for _,v in yv)/w))
    else:
        tau2=pool(rows)[4]  # CFAS uses a Mantel-Haenszel Q centre.
    b,q,w,_=stats(tau2)
    h=t.ppf(.975,df)*sqrt(max(1,q/df)/w) if modified else norm.ppf(.975)/sqrt(w)
    return exp(b),exp(b-h),exp(b+h)


def grid():
    return {bits:fit(data(*bits[:3]),*bits[3:]) for bits in product((0,1),repeat=6)}


def paired(g,j):
    return [(r,g[k[:j]+(1,)+k[j+1:]]) for k,r in g.items() if k[j]==0]


def report():
    g=grid()
    print("above",sum(v[1]>1 for v in g.values()))
    for j in range(6):
        p=paired(g,j)
        print(j,sum(a[1]<=1<b[1] for a,b in p),sum(b[1]<=1<a[1] for a,b in p))
    for x in (0,1):
        for y in (0,1):
            for z in (0,1):
                print(x,y,z,*[tuple(round(v,5) for v in g[x,y,z,i,i,i]) for i in (0,1)])
    print("omit",[(i,round(fit(SJ[:i]+SJ[i+1:],1,1,1)[1],5)) for i in range(9)])
def wide(omit=None):
    out=[]
    for flags in product((0,1),repeat=5):
        extras=tuple(r for r,on in zip(LIVE[6:]+(SJ[0],SJ[3],SJ[8]),flags) if on)
        for method in product((0,1),repeat=3):
            out.append((flags,method,*(fit(tuple(r for i,r in enumerate(data(1,0,h)) if i!=omit)+extras,*method) for h in (0,1))))
    return out


def tally(results):
    from collections import Counter
    return Counter((a[1]>1,b[1]>1) for _,_,a,b in results)


if __name__=="__main__":
    report()
    for omit in [None,*range(6)]:
        w=wide(omit)
        print(omit,tally(w))
        if omit is None:
            print("exceptions",[(f,m,a,b) for f,m,a,b in w if b[1]<=1])

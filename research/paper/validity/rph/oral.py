"""Invert rounded forest plots. No private records. Source mapping in oral.md."""
from math import exp, sqrt, erfc
from itertools import product
from statistics import NormalDist
from scipy.stats import chi2
from cfas import effect

SIZES={'M':(36,37),'P':(54,55),'O':(67,67),'Z':(100,100),'R':(60,60)}
ROWS={
    2:dict(M=(104,39,277),P=(110,50,238),O=(115,55,242),Z=(45,19,106)),
    3:dict(P=(144,31,679),O=(135,29,630),Z=(126,33,485),R=(203,18,2306)),
    4:dict(M=(92,35,243),O=(127,58,280),Z=(40,17,92),R=(146,68,316)),
    5:dict(M=(104,39,277),P=(110,50,238),R=(109,49,242))}
Z95=NormalDist().inv_cdf(.975)


def compatible(key,target,z=Z95):
    n,m=SIZES[key]
    for h in ([n,52] if key=='P' else [n]):
        for a,c in product(range(1,h),range(1,m)):
            y,v=effect((a,h,c,m))
            if all(abs(exp(y+i*z*sqrt(v))*100-b)<.5
                   for i,b in zip((0,-1,1),target,strict=True)):
                yield (a,h,c,m)


def pool(data):
    if len(data)<2:
        raise ValueError('at least two trials')
    terms=[effect(r) for r in data]
    w=[1/v for _,v in terms]
    s=sum(w)
    y=sum(t*u for (t,_),u in zip(terms,w))/s
    q=sum(u*(t-y)**2 for (t,_),u in zip(terms,w))
    df=len(w)-1
    return (tuple(round(exp(y+i*Z95/sqrt(s)),2) for i in (0,-1,1)),
            tuple(round(100*u/s,2) for u in w),round(erfc(abs(y)*sqrt(s/2)),5),
            round(chi2.sf(q,df),5),round(100*max(0,1-df/q),2) if q else 0)


def report():
    for fig,rows in ROWS.items():
        matches=[list(compatible(k,t)) for k,t in rows.items()]
        print(fig,matches)
        print('1.96 differs', [k for (k,t),m in zip(rows.items(),matches)
                               if list(compatible(k,t,1.96))!=m])
        values={pool(d) for d in product(*matches)}
        print(len(values),sorted(values)[:2])
        if fig==4:
            for i,k in enumerate(rows):
                print('omit',k,{pool(d[:i]+d[i+1:]) for d in product(*matches)})


if __name__=='__main__':
    report()


def joint(key):
    """Conditional on losses being clinical pregnancies ending before ongoing."""
    ongoing,loss,clinical=[list(compatible(key,ROWS[f][key])) for f in (2,3,4)]
    for o,l,c in product(ongoing,loss,clinical):
        if o[1::2]==l[1::2]==c[1::2] and all(
                o[i]+l[i]<=c[i] for i in (0,2)):
            yield o,l,c


if __name__=='__main__':
    for key in ('O','Z'):
        print(key,'conditional joint',list(joint(key)))

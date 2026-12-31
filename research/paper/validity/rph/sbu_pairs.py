"""Reconcile two forest plots with the same seven trials and two selection stages."""
import csv,sys
from pathlib import Path
from hashlib import sha256
from fractions import Fraction as F
from math import log
from plot_links import mh,summary
from strategy import assigned


def data():
    with Path(__file__).with_suffix('.csv').open() as f:
        rows=list(csv.reader(f))[1:]
    arms={}
    for key,bias,*values in rows:
        a,n,c,m,b,u,d,v=map(int,values)
        if not (0<b<=u<=n and 0<d<=v<=m and 0<=a-b<=n-u and 0<=c-d<=m-v):
            raise ValueError(key)
        if key in arms:
            raise ValueError('repeated trial')
        arms[key]=((c,m,a,n),(d,v,b,u))
    return arms


def odds(rows):
    # Random effects with Q about the Mantel-Haenszel common odds ratio.
    r=s=0
    y=[]
    w=[]
    for c,m,a,n in rows:
        b=n-a
        d=m-c
        r+=a*d/(m+n)
        s+=b*c/(m+n)
        y.append(log(a*d/(b*c)))
        w.append(1/(1/a+1/b+1/c+1/d))
    q=sum(t*(x-log(r/s))**2 for x,t in zip(y,w))
    tau=max(0,(q-len(w)+1)/(sum(w)-sum(t*t for t in w)/sum(w)))
    u=[1/(1/t+tau) for t in w]
    return summary(sum(t*x for x,t in zip(y,u))/sum(u),1/sum(u)),q


def split(pair):
    (c,m,a,n),(d,v,b,u)=pair
    # Exact per-trial risk ratio identity including any changed event counts.
    return F(a*m,n*c), F(b*v,u*d), F(v*n,m*u), F(b*c,a*d)


def difference(rows):
    return sum(F(a,n)-F(c,m) for c,m,a,n in rows)/len(rows)


def verify(root):
    for fig,digest in [(1,'23184ffc13ad746043f3d1cfd6c2fcd0a0d32cf0ecb48a5d7be47095203ff9b9'),
                       (4,'549bc226afe267aa550435ad0d89c752fc76613d3297c96e8105400f5d5e9ac7')]:
        if sha256((root/f'sbu5_{fig}.svg').read_bytes()).hexdigest()!=digest:
            raise ValueError('figure changed')
    arms=data()
    if [arms[k][0] for k in ('STAR','O19','S13','Y21')]!=assigned(56,True):
        raise ValueError('reconstruction differs')
    for k,pair in arms.items():
        print(k,*[round(float(x),5) for x in split(pair)])
    for subset in (arms,list(arms)[:2]):
        for stage in (0,1):
            rows=[arms[k][stage] for k in subset]
            print(len(rows),stage,tuple(map(sum,zip(*rows))),odds(rows),
                  summary(*mh(rows)),float(difference(rows)))
    for stage in (0,1):
        print('leave one out', [round(odds([v[stage] for j,v in arms.items() if j!=k])[0][3],4)
                               for k in arms])


if __name__=='__main__':
    verify(Path(sys.argv[1]))

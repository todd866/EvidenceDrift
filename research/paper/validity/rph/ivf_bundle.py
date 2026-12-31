"""Reproduce Datta et al. Fig 6, then perturb eligibility at the strategy boundary."""
from math import exp, log, sqrt
import csv
import sys

# mild events, mild assigned, conventional events, conventional assigned
ROWS = dict(Casano=(60,205,63,207), Oudshoorn=(91,253,104,266),
            Heijnen=(92,205,102,199), Liu=(19,97,17,94),
            vanTilborg=(117,261,106,250), Zhang=(140,285,176,279))
BASE = tuple(ROWS)[:-1]
OTHER = tuple(k for k in BASE if k != 'Heijnen')


def mh(rows):
    """Fixed Mantel-Haenszel risk ratio, Greenland-Robins log variance."""
    r=s=v=0.
    for a,n,c,m in rows:
        if not (0<=a<=n and 0<=c<=m and min(n,m)>0):
            raise ValueError('invalid arm')
        r+=a*m/(n+m)
        s+=c*n/(n+m)
        v+=((a+c)*n*m-a*c*(n+m))/(n+m)**2
    if min(r,s)<=0:
        raise ValueError('undefined log RR')
    d=1.959963984540054*sqrt(v/(r*s))
    return r/s,exp(log(r/s)-d),exp(log(r/s)+d)


def sensitivity(rows):
    """Positive-event log RR, MH-centred Q and DL random effects with normal CI."""
    fixed=mh(rows)[0]
    y=[log(a*m/(c*n)) for a,n,c,m in rows]
    w=[1/(1/a-1/n+1/c-1/m) for a,n,c,m in rows]
    q=sum(t*(v-log(fixed))**2 for t,v in zip(w,y))
    df=len(rows)-1
    tau2=max(0,(q-df)/(sum(w)-sum(t*t for t in w)/sum(w)))
    u=[1/(1/t+tau2) for t in w]
    mu=sum(t*v for t,v in zip(u,y))/sum(u)
    d=1.959963984540054/sqrt(sum(u))
    return q,100*max(0,1-df/q) if q else 0,exp(mu),exp(mu-d),exp(mu+d)


def scenarios():
    for name,keys in [('published',BASE),('drop_Heijnen',OTHER),
                      ('add_Zhang',BASE+('Zhang',)),('swap',OTHER+('Zhang',)),
                      ('two_bundles',('Heijnen','Zhang'))]:
        rows=[ROWS[k] for k in keys]
        yield [name,len(keys),sum(n+m for _,n,_,m in rows),
               *[f'{x:.5f}' for x in mh(rows)+sensitivity(rows)]]


if __name__=='__main__':
    out=csv.writer(sys.stdout,lineterminator='\n')
    out.writerow('rule trials denominator rr lower95 upper95 Q I2_pct DL DL_low DL_high'.split())
    out.writerows(scenarios())

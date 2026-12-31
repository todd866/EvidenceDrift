"""Sensitivity analysis only. No parameters are fitted to people or models."""
from math import sqrt,ceil
from statistics import NormalDist

def radius(c,a,r,d):
    if not (0<c<=1 and 0<=a<=1 and 0<=r<=1 and 0<d<=1):raise ValueError
    return 1-(c+d)/2 + sqrt((c-d)**2+4*a*d*r)/2

def path(c,a,r,d,steps=20):
    x,m=1.,0.
    for _ in range(steps):
        x,m=(1-c)*x+a*m,(1-d)*m+d*r*x
    return x,m

def person_years(rate,rr):
    # Equal person-time per group. Wald approximation on log rate ratio.
    from math import log
    z=NormalDist()
    return ceil(2*(z.inv_cdf(.975)+z.inv_cdf(.8))**2*(1+1/rr)/(rate*log(rr)**2))

if __name__=='__main__':
    for r in [.25,.75,1.]:
        for p in [0.,.5,1.]:
            for d in [.1,.8]:
                a=.4*(1-p)
                rho=radius(.2,a,r,d)
                x,m=path(.2,a,r,d)
                print('reuse provenance refresh radius x20 m20',r,p,d,round(rho,4),round(x,4),round(m,4))
    for rate in [10,30,100]:
        for rr in [1.5,2]:
            n=person_years(rate/100000,rr)
            print('assumed base per 100k, ratio, total person-years, years for 5k or 100k',rate,rr,n,round(n/5000,2),round(n/100000,2))

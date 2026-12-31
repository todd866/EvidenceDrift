"""Reconstruct CFAS Fig 5a and separate choice of population from route pooling."""
from math import exp, log, sqrt
from itertools import product
from statistics import NormalDist

# Vaginal then IM, events and totals. Fig 5a order.
FIG = ((60,231,185,421),(21,55,19,54),(235,750,230,750))
ALT = ((63,231,186,421),(21,55,19,44),(235,721,230,726))


def effect(row):
    a,n,c,m = row
    if not (0<a<n and 0<c<m):
        raise ValueError("need nonzero cells")
    return log(a*(m-c)/((n-a)*c)), 1/a+1/(n-a)+1/c+1/(m-c)


def pool(rows):
    if len(rows)<2:
        raise ValueError("need multiple trials")
    y,v = zip(*(effect(r) for r in rows))
    mh = log(sum(a*(m-c)/(n+m) for a,n,c,m in rows) /
             sum((n-a)*c/(n+m) for a,n,c,m in rows))
    q = sum((e-mh)**2/s for e,s in zip(y,v))
    sw = sum(1/s for s in v)
    df = len(y)-1
    tau = max(0., (q-df)/(sw-sum(1/s**2 for s in v)/sw))
    w = [1/(s+tau) for s in v]
    b = sum(x*e for x,e in zip(w,y))/sum(w)
    h = NormalDist().inv_cdf(.975)/sqrt(sum(w))
    return (exp(b),exp(b-h),exp(b+h),q,tau,max(0.,1-df/q) if q else 0,
            *(x/sum(w) for x in w))

def split(rows):
    # Independent studies. One micronised tablet/insert regimen versus two gels.
    y,v = effect(rows[0])
    g,lo,hi,*_ = pool(rows[1:])
    s = log(hi/lo)/(2*NormalDist().inv_cdf(.975))
    d = y-log(g)
    h = NormalDist().inv_cdf(.975)*sqrt(v+s*s)
    return exp(d),exp(d-h),exp(d+h)


def sensitivity():
    # Conditional exercise. Missing participants stay in assigned arms.
    for first,i,j,k in product((FIG[0],ALT[0]),range(11),range(30),range(25)):
        rows = (first,(21,55,19+i,54),(235+j,750,230+k,750))
        yield pool(rows)[:6]+split(rows)


if __name__ == "__main__":
    for rows in (FIG,ALT):
        print("full",pool(rows),"gels",pool(rows[1:]),"ratio",split(rows))
    scenarios = list(sensitivity())
    print(len(scenarios),[(min(x),max(x)) for x in zip(*scenarios)])
    print("includes one",sum(r[1]<=1<=r[2] for r in scenarios))

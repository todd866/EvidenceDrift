"""Cochrane CD009788 Analysis 1.7. Independent two-study scalar check."""
from math import log,exp,sqrt
from itertools import product
Z=1.95996398454
def iv(a,n,c,m):
    assert 0<=a<=n and 0<=c<=m
    assert (a,c) not in [(0,0),(n,m)]
    if min(a,n-a,c,m-c)==0:
        a,n,c,m=a+.5,n+1,c+.5,m+1
    return log(a*m/(n*c)),1/a-1/n+1/c-1/m
def combine(one,two):
    y,v=iv(*one)
    z,w=iv(*two)
    q=(y-z)**2/(v+w)
    tau=max(0,(q-1)*(v+w)/2)
    a,b=1/(v+tau),1/(w+tau)
    mu=(a*y+b*z)/(a+b)
    half=Z/sqrt(a+b)
    return tuple(round(exp(x),2) for x in (mu,mu-half,mu+half))+(round(100*max(0,1-1/q)) if q else 0,)
def fits(n,m,p,r):
    return [(x,y) for x,y in product(range(p+1),range(r+1))
            if (x,y) not in [(0,0),(p,r)]
            and combine((5,n,6,m),(x,p,y,r))==(.88,.37,2.11,0)]
for n,m in [(18,17),(17,18)]:
    for p,r in [(31,27),(27,31)]:
        print('arm sizes',n,m,p,r,fits(n,m,p,r))
assert not fits(18,17,31,27)
assert fits(17,18,31,27)==[(2,2)]
# Allow any split of 58 within the full and usual randomised groups.
for n,m in [(18,17),(17,18)]:
    print('alternative splits',[(p,58-p,x,y) for p in range(12,42)
           for x,y in fits(n,m,p,58-p)])
for a,b in [((5,17,6,18),(2,31,2,27)),((5,18,6,17),(2,31,2,27)),
            ((5,18,6,17),(3,41,4,44)),((1,18,1,17),(3,41,4,44))]:
    print(a,b,combine(a,b))
# Restrict the pilot to its psychiatric subset. Even granting any
# single Welcome Basket event pair with 31/27 denominators, check fit.
for n,m in [(18,17),(17,18)]:
    psych=[(a,c) for a,c in product(range(32),range(28))
           if (a,c) not in [(0,0),(31,27)]
           and combine((1,n,1,m),(a,31,c,27))==(.88,.37,2.11,0)]
    print('psychiatric-only',n,m,psych)

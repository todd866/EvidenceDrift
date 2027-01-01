"""Exact finite-sample sensitivity. Margins from SOLUTIONJOINT and LUR_JOINT."""
from fractions import Fraction as F
from itertools import product

def tables(n, a, b):
    # n eligible, a with first feature, b with second. x has both.
    for x in range(max(0,a+b-n),min(a,b)+1):
        yield x, F(x,a)-F(b-x,n-a)

def pairs(left,right,n,m):
    for (i,u),(j,v) in product(tables(*left),tables(*right)):
        yield i,j,u,v,F(i,n)-F(j,m)

def pp(x):
    return round(100*float(x),4)

def report(rows):
    vals=[r[-1] for r in rows]
    print(len(vals),pp(min(vals)),pp(max(vals)))

sol=list(pairs((139,61,59),(132,45,53),211,226))
assert len(sol)==2760
for positive in [False,True]:
    subset=[r for r in sol if not positive or min(r[2:4])>=0]
    report(subset)
    i,j,u,v,g=min((r for r in subset if r[-1]<0),key=lambda r:r[3]-r[2])
    print('threshold',i,j,pp(u),pp(v),pp(v-u),pp(g))
    assert (i,j)==((26,28) if positive else (0,1))
    for limit in [5,10,20,30]:
        print('limit',limit,end=' ')
        report([r for r in subset if abs(r[3]-r[2])<=F(limit,100)])
# Observed joint remission comparison. First feature now symptom remission,
# second functional remission. Use whole classified sample in each arm.
other=list(pairs((106,53,41),(98,23,18),106,98))
report(other)
report([r for r in other if min(r[2:4])>=0])
i,j,u,v,g=next(r for r in other if r[:2]==(33,12))
print('observed',pp(u),pp(v),pp(v-u),pp(g))
print('independent margins',pp(F(53*41,106**2)-F(23*18,98**2)))
i,j,u,v,g=min((r for r in sol if min(r[2:4])>=0 and r[-1]<=-F(1,20)),
               key=lambda r:r[3]-r[2])
assert (i,j)==(26,40)
print('five points',i,j,pp(v-u),pp(g))

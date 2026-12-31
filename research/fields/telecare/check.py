"""Exact ranges using only the displayed percentages and responder counts."""
from fractions import Fraction as F
from itertools import product

def denominators(count,pct,limit):
    return [d for d in range(count,limit+1) if abs(200*count-2*pct*d)<=d]

for outcome,a,p,b,q,label in [('PTSD',73,25,49,17,16),('Depression',86,30,59,21,17)]:
    pairs=list(product(denominators(a,p,332),denominators(b,q,334)))
    rr=[F(a*y,b*x) for x,y in pairs]
    odds=[F(a*(y-b),b*(x-a)) for x,y in pairs]
    print(outcome,len(pairs),'RR and OR ranges',*(round(float(z),5) for z in [min(rr),max(rr),min(odds),max(odds)]))
    assert max(rr)<F(2*label-1,20)
    assert any(abs(x-label*F(1,10))<=F(1,20) for x in odds)

base,no_work,half=49346,112081,110089
for threshold in [50000,100000,200000]:
    print('threshold, break-even share of work credit, minimum volume fraction',
          threshold,float(F(no_work-threshold,no_work-base)),float(F(half-base,threshold+half-2*base)))

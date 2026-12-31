"""Mutz supplement Table 6. Each row with a numerical ECT discontinuation OR."""
from math import sqrt,exp,log
from itertools import product
from decimal import Decimal, ROUND_HALF_UP

rows = [
 ('Gregory L-S',23,23,.66,.19,2.35),('Brandon',53,42,.41,.14,1.24),
 ('Gregory B-S',23,23,.52,.14,1.93),('Gregory B-L',23,23,.79,.20,3.06),
 ('Kayser',13,12,1.50,.20,11.00),('Fitzgerald',21,19,7.38,.36,152.82),
 ('Kellner F-H',81,77,.93,.46,1.89),('Ranjkesh F-H',15,15,.62,.09,4.34),
 ('Sienaert',41,40,1.13,.39,3.28),('Bjolseth',36,37,.75,.16,3.62),
 ('Eschweiler',46,46,1,.23,4.26),('Kellner B-H',72,77,.82,.39,1.73),
 ('Ranjkesh B-H',15,15,.29,.03,3.12),('Sackeim',46,44,6.45,.74,55.95),
 ('Kellner F-B',81,72,1.13,.54,2.37),('Ranjkesh F-B',15,15,2.15,.17,26.67),
 ('Rosa',20,22,3.33,.57,19.60),('Keshtkar',40,35,1.33,.45,3.98)]

def rnd(x):
    return float(Decimal(str(x)).quantize(Decimal('.01'),rounding=ROUND_HALF_UP))

def effect(a,b,c,d):
    if min(a,b,c,d)==0:
        a,b,c,d=[x+.5 for x in (a,b,c,d)]
    r=a*d/(b*c)
    h=1.95996398454*sqrt(1/a+1/b+1/c+1/d)
    return r,r*exp(-h),r*exp(h)

matches={}
for label,n,m,r,l,u in rows:
    choices=[(a,c) for a,c in product(range(n+1),range(m+1))
             if tuple(map(rnd,effect(a,n-a,c,m-c)))==(r,l,u)]
    matches[label]=choices
    print(label,choices)

def pooled(tables):
    # Inverse variance at tau^2=0, and Mantel-Haenszel as cross-check.
    weights=[1/sum(1/v for v in cells) for cells in tables]
    center=sum(w*log(effect(*cells)[0]) for w,cells in zip(weights,tables))/sum(weights)
    h=1.959964/sqrt(sum(weights))
    mh=sum(a*d/(a+b+c+d) for a,b,c,d in tables)/sum(b*c/(a+b+c+d) for a,b,c,d in tables)
    return tuple(round(exp(center+x),4) for x in [-h,0,h]),round(mh,4)

fig=[(21,60,21,56),(2,13,3,12),(9,32,8,32)]
for a,b in product([0,1],repeat=2):
    tables=fig.copy()
    if a: tables[0]=(22,59,24,53)
    if b: tables[2]=(8,32,9,32)
    print('text, swapped',a,b,pooled(tables))
print('Rosa',effect(5,15,2,20))
assert [k for k,v in matches.items() if not v]==['Brandon','Rosa']
assert [matches['Kellner '+k] for k in ['F-H','B-H','F-B']]==[[(21,21)],[(17,21)],[(21,17)]]
assert tuple(rnd(x) for x in pooled(fig)[0])==(.54,.95,1.67)
for n,p,k in [(77,312,24),(81,272,22),(72,236,17)]:
    assert [i for i in range(n+1) if (2*p-1)*n<=2000*i<(2*p+1)*n]==[k]
print('recorded adverse reasons',effect(8,73,4,73))
for n in range(1,64):
    if all(any((2*p-1)*n<=2000*i<(2*p+1)*n for i in range(n+1)) for p in [193,175,70,53]):
        print('candidate reason denominator',n)

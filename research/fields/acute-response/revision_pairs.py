"""Aggregate transcriptions of Gardner Tables 3/4 and O'Donoghue Table II."""
from math import comb, erfc, sqrt
from itertools import product
from collections import Counter

def sign(a,b):
    return min(1,2*sum(comb(a+b,j) for j in range(min(a,b)+1))/2**(a+b))

def signed(deltas):
    # Omit zero differences. Average absolute ranks, doubled for exact arithmetic.
    ds=[x for x in deltas if x]
    ranks=[1+2*sum(abs(y)<abs(x) for y in ds)+sum(abs(y)==abs(x) for y in ds) for x in ds]
    s=abs(sum(r if x>0 else -r for x,r in zip(ds,ranks)))
    z=s/sqrt(sum(r*r for r in ranks))
    counts=Counter({0:1})
    for r in ranks:
        out=Counter()
        for v,n in counts.items():
            out[v-r]+=n
            out[v+r]+=n
        counts=out
    exact=sum(n for v,n in counts.items() if abs(v)>=s)/2**len(ds)
    return z,erfc(z/sqrt(2)),exact

# Ordered pairs (initial, later). U unnecessary, Y necessary, ? unsure.
us={'UU':30,'UY':33,'YU':9,'YY':189}
vol={'UU':7,'UY':19,'YU':7,'YY':151}
inv={'UU':22,'UY':14,'YU':2,'YY':38}
assert {k:us[k]-vol[k]-inv[k] for k in us}=={'UU':1,'UY':0,'YU':0,'YY':0}
assert sum(us.values())==261
print('US exact McNemar',sign(33,9),'continuity corrected',(33-9-1)**2/42)
print('US conditional on initially unnecessary, voluntary/involuntary',19/26,14/36)
ie={'YY':35,'UY':6,'YU':12,'UU':11,'Y?':3,'U?':1}
assert sum(ie.values())==68
assert sum(n for k,n in ie.items() if 'Y' in k)==56
assert sum(n for k,n in ie.items() if 'U' in k)==30
print('Irish change',22/68,'net',-9/68,'loss/gain exact',sign(12,6))
def run(u,y,d):
    values={'U':u,'Y':y,'?':d}
    return signed([values[b]-values[a] for (a,b),n in ie.items() for _ in range(n)])
for u,y,d in [(0,2,1),(0,1,0),(0,1,1),(0,1,-1),(0,1,2)]:
    print('U Y ?',(u,y,d),run(u,y,d))
# Any three distinct levels have two adjacent gaps either equal or ordered.
results={tuple(round(x,6) for x in run(u,y,d))
         for u,y,d in product(range(4),repeat=3) if u<y}
print('all weak orders with U<Y',sorted(results))
assert len(results)==11 and all(round(z,2)!=2.05 for z,_,_ in results)
# Independent enumeration by groups of identical ranks for the midpoint.
# 4 uncertain transitions have rank 2.5, 18 directional changes rank 13.5.
target=abs((3-1)*5+(12-6)*27)
tail=sum(comb(4,i)*comb(18,j) for i in range(5) for j in range(19)
         if abs((2*i-4)*5+(2*j-18)*27)>=target)
assert tail/2**22==run(0,2,1)[2]
assert run(0,1,0)[2]==sign(15,6)
assert all(run(0,3,k)[2]>.10 for k in (1,2))

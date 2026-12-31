"""Aggregate compatibility only. Scores are synthetic."""
from collections import Counter
from statistics import mean, stdev

def compatible(cap, response, remission):
    def hits(n,p):
        return [k for k in range(n+1) if 2*abs(1000*k-n*p)<=n]
    return [(n,a,b) for n in range(1,cap+1)
            for a in hits(n,response) for b in hits(n,remission) if b<=a]

assert compatible(76,971,913)==[(69,67,63)]
assert compatible(78,904,712)==[(52,47,37),(73,66,52)]
# An extra five scores in the guided arm can add at most five remitters.
assert 47+(69-64)<63 and 42+(73-67)<52

g=Counter({1:15,2:9,5:8,6:15,8:1,9:1,10:7,11:1,13:5,16:2})
c=Counter({1:16,2:2,5:8,6:16,8:1,9:6,10:9,13:1,16:8})
def verify(hist,n,rem,response,m,sd):
    x=list(hist.elements())
    assert min(hist.values())>=0 and len(x)==n
    assert sum(v<=7 for v in x)==rem
    assert (round(mean(x),1),round(stdev(x),1))==(m,sd)
    # An illustrative common starting score of 23 would give these counts.
    assert sum(2*v<=23 for v in x)==response
    return sum(x),sum(v*v for v in x)

verify(c,67,42,58,6.7,4.7)
for swaps in range(8):
    assert verify(g,64,47,57,5.6,4.2)==(358,3114)
    delta=(47-g[7])/64-(42-c[7])/67
    print(swaps,round(100*delta,4))
    assert (delta<0)==(swaps==7)
    if swaps<7:
        g.subtract([1,5,6])
        g.update([2,3,7])

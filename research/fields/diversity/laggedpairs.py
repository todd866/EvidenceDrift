"""Finite extension of the public RayBeat timing example."""
from collections import Counter
from fractions import Fraction as F
from itertools import permutations, product, combinations
from math import comb


def frame(t,q):
    a,b,c,d = [(t%16 >> i)&1 for i in (3,2,1,0)]
    return a,b,c,a^b,b^c^q,c^d


def law(q,slots):
    return Counter(tuple(frame(t+k,q)[i-1] for i,k in slots) for t in range(16))


def tv(p,r):
    assert sum(p.values())==sum(r.values())
    return F(sum(abs(p[x]-r[x]) for x in p.keys()|r.keys()),2*sum(p.values()))


def separation(slots):
    return tv(law(0,slots),law(1,slots))


def totals(q,n):
    # Number of strings giving each triple of totals.
    counts = Counter({(0,0,0):1})
    for _ in range(n):
        nxt = Counter()
        for (x,y,z),m in counts.items():
            for b,c in product(range(2),repeat=2):
                nxt[x+b,y+c,z+(b^c^q)] += m
        counts = nxt
    return counts


def majority(n,p):
    return sum(comb(n,k)*p**k*(1-p)**(n-k) for k in range(n//2+1,n+1))


def report():
    print('perfect oriented pairs with lag (slots)')
    for i,j in permutations(range(1,7),2):
        lags = [k for k in range(16) if separation([(i,0),(j,k)])==1]
        if lags:
            print(i,j,lags)
    print('simultaneous distinguishing triples')
    for s in combinations(range(1,7),3):
        if separation([(i,0) for i in s]):
            print(s)
    print('decoder successes in 16 phases by lag')
    print([sum(frame(t,0)[4]==frame(t+k,0)[1] for t in range(16)) for k in range(9)])
    print('independent pairs one slot off, correct majority')
    for n in (1,3,5,9,11):
        print(n,round(float(majority(n,F(3,4))),6))
    print('n and optimal equal-prior accuracy using three aligned column totals')
    for n in (1,2,3,4,8,16,32):
        print(n,round(float((1+tv(totals(0,n),totals(1,n)))/2),6))


if __name__ == '__main__':
    report()

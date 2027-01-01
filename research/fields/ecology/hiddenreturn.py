"""Enumerate partial views of directed multilayer ties without releasing identifiers."""
from collections import defaultdict
from itertools import combinations
from math import comb
from crossreturn import DIGESTS, layers
import sys


def masks(arcs):
    keys = sorted({tuple(sorted(key)) for key in arcs})
    out = defaultdict(lambda: [0,0])
    for n,(a,b) in enumerate(keys):
        for d,key in enumerate(((a,b),(b,a))):
            for l in arcs.get(key,()):
                out[l][d] |= 1<<n
    return [tuple(out[k]) for k in sorted(out)]


def combine(rows):
    x = y = 0
    for a,b in rows:
        x |= a
        y |= b
    return x,y


def stats(rows, full):
    x,y = combine(rows)
    return ((x|y).bit_count(), (x&y).bit_count(), ((x^y)&full).bit_count())


def counts(arcs,k):
    # Independent analytic totals for all k-layer views.
    n = len(set().union(*arcs.values()))
    total = comb(n,k)
    def hit(ls):
        return total-comb(n-len(ls),k)
    seen = both = partial = 0
    for a,b in {tuple(sorted(key)) for key in arcs}:
        x,y = arcs.get((a,b),set()),arcs.get((b,a),set())
        z = hit(x|y)
        seen += z
        complete = hit(x)+hit(y)-z
        both += complete
        if x and y:
            partial += z-complete
    return total,seen,both,partial


def independent(arcs,k):
    # Independent loss of directed records, same inclusion chance per record.
    n = len(set().union(*arcs.values()))
    loss = (n-k)/n
    seen = both = 0.
    for a,b in sorted({tuple(sorted(key)) for key in arcs}):
        x,y = len(arcs.get((a,b),())),len(arcs.get((b,a),()))
        seen += 1-loss**(x+y)
        both += (1-loss**x)*(1-loss**y)
    return seen,both


def matched(dist):
    groups = defaultdict(list)
    for s,values in dist.items():
        for b,h in values:
            groups[s,b].append(h)
    _,s,b = max((max(v)-min(v),s,b) for (s,b),v in groups.items())
    v = groups[s,b]
    return s,b,min(v),max(v),len(v),sum(len(w) for (a,c),w in groups.items()
                                        if a>c and 5*(max(w)-min(w))>=a-c)


def error(dist):
    # Minimum sum of absolute errors for a rule seeing only the two counts.
    groups = defaultdict(list)
    for s,values in dist.items():
        for b,h in values:
            groups[s,b].append(h)
    total = sum(len(v) for v in groups.values())
    loss = 0
    for v in groups.values():
        median = sorted(v)[len(v)//2]
        loss += sum(abs(h-median) for h in v)
    return loss,total


def main(path):
    for name in DIGESTS:
        arcs = layers(path,name)
        rows = masks(arcs)
        x,y = combine(rows)
        full = x&y
        n = len(rows)
        p,q,_ = stats(rows,full)
        print(name,n,p,q)
        print("k, views, seen, both, partial, fraction pairs seen, fraction both recovered, hidden among apparent one-way, pooled both share")
        for k in [1,4,8,n//2,n]:
            t,s,b,h = counts(arcs,k)
            print(k,t,s,b,h,*(f"{v:.4f}" for v in [s/(t*p),b/(t*q),h/(s-b),b/s]))
        dist = defaultdict(list)
        for sample in combinations(rows,4):
            s,b,h = stats(sample,full)
            dist[s].append((b,h))
        assert tuple(sum(a) for a in zip(*((1,s,b,h) for s,v in dist.items() for b,h in v)))==counts(arcs,4)
        print("4-layer views above full both share",
              sum(b*p>q*s for s,v in dist.items() for b,h in v))
        print("4-layer covered at least quarter, above full share",
              sum(len(v) for s,v in dist.items() if s*4>=p),
              sum(b*p>q*s for s,v in dist.items() if s*4>=p for b,h in v))
        v,s = max((max(v)[0]-min(v)[0],s) for s,v in dist.items())
        print("widest range matched on seen",s,min(dist[s]),max(dist[s]),len(dist[s]))
        print("matched seen, both, min/max hidden, witnesses, all views admitting >=20pp spread",*matched(dist))
        print("minimum absolute error sum and views",*error(dist))
        print("independent at 4/n, mean seen and both",*(f"{v:.2f}" for v in independent(arcs,4)))
        print("4 densest",stats(sorted(rows,key=lambda r:-(r[0]|r[1]).bit_count())[:4],full))
        print("smallest k for half expected pairs, both",
              *(next(k for k in range(1,n+1) if 2*counts(arcs,k)[i]>=target*comb(n,k))
                for i,target in ((1,p),(2,q))))


if __name__=="__main__":
    main(sys.argv[1])

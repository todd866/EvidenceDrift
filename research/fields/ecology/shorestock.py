"""Supply plans for four hypothetical meeting parties. A lost stock leaves its party present."""
from functools import lru_cache
from itertools import product,combinations
from pathlib import Path
import sys
import numpy as np
from shorecarry import choices,need,GROUPS
from shorecuts import crosses
from temarafamilies import H,inventory
from temarashore import SITES,grid,levels,paths
from shoreedge import distance,segments

BITS = (1,2,4,8)


def spans(groups):
    return all(any(crosses(c,s) for c in groups) for s in range(1,8))


PLANS = [p for k in (1,2,3) for p in combinations(GROUPS,k)
         if spans(p) and all(not spans(p[:i]+p[i+1:]) for i in range(k))]


def menu(o,radius):
    # Maximal sets of short-route carriers present together at one meeting.
    return tuple((g,b) for (g,b),r in o.items() if r<=radius and
                 all(o[g,b|i]>radius for i in BITS if i&g and not i&b))


@lru_cache(None)
def amounts(g,b,reserve):
    n = g.bit_count()
    result = []
    for v in product(*(range(3) if i&b else (0,) for i in BITS)):
        if sum(v)-(max(v) if reserve else 0)>=n:
            if all(not all(x<=y for x,y in zip(prev,v)) for prev in result):
                result.append(v)
    return result


@lru_cache(None)
def stocks(events,reserve):
    best = [9]*5
    for loads in product(*(amounts(g,b,reserve) for g,b in events)):
        v = tuple(map(sum,zip(*loads)))
        best[0] = min(best[0],max(v))
        for i,x in enumerate(v,1):
            if x==0:
                best[i] = min(best[i],max(v))
    return tuple(best)


@lru_cache(None)
def options(g,b,failures):
    # One common loading instruction must cover each listed single loss.
    available = [i for i in range(4) if (1<<i)&failures]
    result = []
    for v in product(*(range(3) if i&b else (0,) for i in BITS)):
        if sum(v)-max(v[i] for i in available)>=g.bit_count():
            if not any(all(x<=y for x,y in zip(prev,v)) for prev in result):
                result.append(v)
    return result


@lru_cache(None)
def budget(events,failures):
    return min((max(map(sum,zip(*loads))) for loads in
                product(*(options(g,b,failures) for g,b in events))),default=9)


def cover(cost,stock):
    # Number of complete instructions needed to cover all single losses.
    n = [0]+[9]*15
    for mask in range(1,16):
        if cost[mask]<=stock:
            for old in range(16):
                n[mask|old] = min(n[mask|old],1+n[old])
    return n[15]


@lru_cache(None)
def solve(m):
    # Sentinel 9 exceeds three meetings times two rations.
    best = [9]*5
    fixed = reserve = selfonly = 9
    cost = [9]*16
    for plan in PLANS:
        for events in product(*([e for e in m if e[0]==g] for g in plan)):
            v = stocks(events,False)
            best = list(map(min,best,v))
            if v[0]<9:
                for mask in range(1,16):
                    if all(v[i+1]<9 for i,b in enumerate(BITS) if mask&b):
                        cost[mask] = min(cost[mask],budget(events,mask))
            fixed = min(fixed,max(v))
            reserve = min(reserve,stocks(events,True)[0])
            if all(g==b for g,b in events):
                selfonly = min(selfonly,max(sum(bool(g&i) for g in plan) for i in BITS))
    assert best[0]<=max(best)<=fixed<=reserve
    assert cost[15]==reserve and [cost[i] for i in BITS]==best[1:]
    return (selfonly,*best,max(best),fixed,reserve,*(cover(cost,s) for s in (2,3,4)))


def cases(root):
    water = levels(root)
    locs = (np.array([SITES[0],SITES[1],H,SITES[2]]),inventory(root))
    for factor in [1,2]:
        z,s,_ = grid(root,factor)
        for t in range(95,106):
            for i,h in enumerate(water[t]):
                if t!=100 and i!=0:
                    continue
                dry = z>h
                for j,loc in enumerate(locs):
                    sites = (loc-[34.5,-7.5])*[-1,1]*240/factor-.5
                    d,snap = paths(dry,s,sites)
                    assert snap<1
                    active = (d<=6).sum(axis=0)>=2
                    for diag in (0,1):
                        shore = distance(np.argwhere(active)*s,segments(z,h,s,diag))
                        for band in [1,2]:
                            trips = d[:,active][:,shore<=band]
                            for walk in [5,6]:
                                o = choices(trips,walk)
                                v = solve(menu(o,3))
                                if (t,i,factor,j,diag,band,walk)==(103,0,1,0,0,1,5):
                                    print("103 example (attending, can supply)",menu(o,3))
                                assert (v[1]<9)==(need(o,15,4)<=3)
                                assert (v[0]<9)==(need(o,15,2)<=3)
                                yield (t,i,factor,j,diag,band,walk,*v)


def main(root):
    a = np.array(list(cases(root)))
    print('self shared lossC lossM lossH lossD adapt fixed reserve')
    for band,walk in [(1,5),(1,6),(2,5),(2,6)]:
        print('band walk',band,walk)
        b = a[(a[:,5]==band)&(a[:,6]==walk)]
        for j in range(3):
            print("stock",j+2,"instructions 1-4 impossible",*[int((b[b[:,1]==0,16+j]==k).sum()) for k in (1,2,3,4,9)])
        for label,block in [('central',b[b[:,1]==0])]+[(i,b[(b[:,0]==100)&(b[:,1]==i)]) for i in range(3)]:
            for stock in ([1,2,3,4,5,6] if label=='central' else [2,3,6]):
                print(label,stock,*(block[:,7:16]<=stock).sum(axis=0))


if __name__=='__main__':
    main(Path(sys.argv[1]))

"""Supply distances for linked coastal meetings. No mapped freshwater assumed."""
from pathlib import Path
import sys
import numpy as np
from temarafamilies import H,inventory
from temarashore import SITES,grid,levels,paths
from shoreedge import distance,segments
from shorecuts import crosses

GROUPS = [i for i in range(1,16) if i.bit_count()>=2]


def threshold(cost):
    return max(min(cost[c] for c in GROUPS if crosses(c,s)) for s in range(1,8))


def choices(d,walk):
    # For each party set, the shortest possible kth carrier route.
    d = np.asarray(d,dtype=float)
    out = {}
    for c in GROUPS:
        members = [j for j in range(4) if (1<<j)&c]
        trips = d[members]
        ok = trips.max(axis=0)<=walk
        for subset in range(1,16):
            if subset&c==subset:
                donors = [j for j in members if subset&(1<<j)]
                out[c,subset] = np.min(d[donors][:,ok].max(axis=0),initial=np.inf)
    return out


def need(options,sources,capacity):
    # Capacity in half-rations. A supplier must attend the meeting.
    costs = {c:np.inf for c in GROUPS}
    for (c,subset),r in options.items():
        if subset&sources==subset and capacity*subset.bit_count()>=2*c.bit_count():
            costs[c] = min(costs[c],r)
    return threshold(costs)


def workload(d,walk):
    # Minimise the largest ration-km carried by any one party.
    # Splitting equally by work makes portions inversely proportional to distance.
    costs = {}
    for c in GROUPS:
        trips = d[[j for j in range(4) if (1<<j)&c]]
        feasible = trips[:,trips.max(axis=0)<=walk]
        with np.errstate(divide='ignore'):
            km = len(trips)/(1/feasible).sum(axis=0)
        costs[c] = km.min(initial=np.inf)
    return threshold(costs)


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
                                v = [need(o,15,k) for k in (2,3,4,8)]
                                single = [need(o,1<<n,8) for n in range(4)]
                                pair = [need(o,c,4) for c in GROUPS if c.bit_count()==2]
                                assert v[2]==v[3]
                                yield (t,i,factor,j,diag,band,walk,*v,*single,*pair,workload(trips,walk))


def main(root):
    a = np.array(list(cases(root)))
    for band,walk in [(1,5),(1,6),(2,5),(2,6)]:
        print('band walk',band,walk,'columns self 1.5x 2x 4x C M H D CM CH MH CD MD HD work')
        for i in range(3):
            block = a[(a[:,5]==band)&(a[:,6]==walk)&(a[:,1]==i)]
            s = block[block[:,0]==100,7:]
            print('100ka',i,'km',*(f'{min(x):.2f}-{max(x):.2f}' for x in s.T))
            if i==0:
                for r in (2,3,4):
                    print('central counts over 88 variants at',r,'km',
                          *[int(v) for v in (block[:,7:]<=r).sum(axis=0)])
                print('min max saving self to 2x',end=' ')
                v = block[np.isfinite(block[:,7])]
                print(len(v),*np.round([min(v[:,7]-v[:,9]),max(v[:,7]-v[:,9])],3))


if __name__=='__main__':
    main(Path(sys.argv[1]))

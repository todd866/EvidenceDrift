"""Which candidate meeting cells carry a four-locality chain?"""
from collections import Counter
from math import comb
from pathlib import Path
import sys
import numpy as np
from scipy import ndimage as ndi
from temarafamilies import H, inventory
from temarashore import SITES, grid, levels, ocean, paths

# Nontrivial bipartitions of four localities, with the last on side B.
def crosses(code,side):
    return bool(code & side and code & (15 ^ side))


def cut(cells):
    return min(sum(v for c,v in cells.items() if crosses(c,s)) for s in range(1,8))


def random_connected(cells,k):
    # Inclusion-exclusion over the seven events "this partition has no link".
    n = sum(cells.values())
    if not cut(cells) or k==0:
        return 0.
    if n-k<cut(cells):
        return 1.
    masks = [(sum(1<<(s-1) for s in range(1,8) if crosses(c,s)),v)
             for c,v in cells.items()]
    hits = 0
    for subset in range(128):
        free = sum(v for m,v in masks if not m&subset)
        hits += (-1)**subset.bit_count()*comb(free,k)
    return hits/comb(n,k)


def audit(codes,exposed):
    all_cells = Counter(int(i) for i in codes if int(i).bit_count()>=2)
    kept = Counter(int(i) for i in codes[exposed] if int(i).bit_count()>=2)
    k = sum(kept.values())
    return sum(all_cells.values()), k, cut(all_cells), cut(kept),random_connected(all_cells,k)


def width(masks,coast,allowed):
    # Every bipartition must be crossed by at least one meeting.
    best = np.full(16,np.inf)
    np.minimum.at(best,masks[allowed],coast[allowed])
    return max(min(best[c] for c in range(16) if crosses(c,s)) for s in range(1,8))


def main(path):
    archived = inventory(path)
    local = np.array([SITES[0],SITES[1],H,SITES[2]])
    water = levels(path)
    for factor in [1,2]:
        z,s,_ = grid(path,factor)
        for tag,loc in [('papers',local),('inventory',archived)]:
            sites = (loc-[34.5,-7.5])*[-1,1]*240/factor-.5
            widths = []
            now = ocean(z,0)
            out = {1:[],2:[]}
            for t in range(95,106):
                for i,h in enumerate(water[t]):
                    dry = z>h
                    coast = ndi.distance_transform_edt(~ocean(z,h),sampling=s)
                    d,offset = paths(dry,s,sites)
                    assert offset<1
                    masks = sum((d[j]<=5).astype(int)<<j for j in range(4))
                    widths.append((t,i,width(masks,coast,dry),width(masks,coast,dry & (z>0))))
                    shared = np.isin(masks,[c for c in range(16) if c.bit_count()>=2])
                    assert not np.any(shared & dry & (coast<=2) & (z<=0) & ~now)
                    for band in out:
                        ok = dry & (coast<=band)
                        out[band].append([t,i,*audit(masks[ok],z[ok]>0)])
            print("arcsec",15*factor,tag,"width thresholds min/100/max all and above, km")
            for j in range(3):
                w = np.array([v[2:] for v in widths if v[1]==j])
                print(j,*(f"{x:.3f}" for col in w.T for x in (min(col),col[5],max(col))))
            for band,rows in out.items():
                print("arcsec",15*factor,tag,"band",band)
                print("100ka scenario, shared cells, above zero, cut, above cut, matched random")
                for t,i,n,k,a,b,r in rows:
                    if t==100:
                        print(i,n,k,a,b,f"{r:.4f}")
                print("case, full links all four, above links all four, no above options, matched expectation, min/max cut")
                for i in [0,1,2]:
                    data = [v for v in rows if v[1]==i]
                    cuts = [v[4] for v in data]
                    print(i,sum(a>0 for a in cuts),sum(v[5]>0 for v in data),
                          sum(v[3]==0 for v in data),f"{sum(v[6] for v in data):.3f}",min(cuts),max(cuts))


if __name__=="__main__":
    main(Path(sys.argv[1]))

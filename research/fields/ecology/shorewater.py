"""Reclassify modern exposure of Témara meeting cells with WorldCover."""
from pathlib import Path
import sys
import numpy as np
from scipy import ndimage as ndi
from scipy.spatial import cKDTree
import rasterio
from temarafamilies import H,inventory
from temarashore import SITES,grid,levels,paths
from shoreedge import distance,segments
from shorecuts import width,cut
from collections import Counter

START = np.array([22800,22800])
SIZE = np.array([3000,3600])


def atlantic(a):
    mask = a==80
    seed = np.zeros_like(mask)
    seed[:,0] = mask[:,0]
    return ndi.binary_propagation(seed,mask=mask)


def coverage(mask,step):
    h,w = mask.shape
    return mask.reshape(h//step,step,w//step,step).sum((1,3))


def read(path,loc):
    with rasterio.open(path) as ds:
        assert ds.shape==(36000,36000) and tuple(ds.bounds)==(-9,33,-6,36)
        a = ds.read(1,window=tuple(zip(START,START+SIZE)))
    assert not (a==0).any()
    wet = atlantic(a)
    edge = wet & ~ndi.binary_erosion(wet)
    scale = grid(path.parent,1)[1]/50
    ij = (loc-[36,-9])*[-1,1]*12000-.5-START
    assert not wet[tuple(np.rint(ij).astype(int).T)].any()
    d = cKDTree(np.argwhere(edge)*scale).query(ij*scale)[0]
    print(path.name,'distance m papers then inventory',*np.rint(d*1000).astype(int))
    return wet


def index(active,factor):
    # Terrain northwest corner at 34.5 N, 7.5 W.
    step = 50*factor
    off = np.array([18000,18000])-START
    assert (off%step==0).all()
    rc = np.argwhere(active)+off//step
    assert np.all(rc>=0) and np.all(rc<SIZE//step)
    return tuple(rc.T)


def main(path):
    archived = inventory(path)
    local = np.array([SITES[0],SITES[1],H,SITES[2]])
    masks = [read(path/name,np.vstack((local,archived))) for name in ['world20.tif','world.tif']]
    water = levels(path)
    for factor in (1,2):
        z,s,_ = grid(path,factor)
        step = 50*factor
        cover = np.array([coverage(a,step) for a in masks])
        for tag,loc in [('papers',local),('inventory',archived)]:
            sites = (loc-[34.5,-7.5])*[-1,1]*240/factor-.5
            out = []
            mid = []
            for t in range(95,106):
                for i,h in enumerate(water[t]):
                    dry = z>h
                    d,offset = paths(dry,s,sites)
                    assert offset<1
                    codes = sum((d[j]<=5).astype(int)<<j for j in range(4))
                    active = np.isin(codes,[c for c in range(16) if c.bit_count()>=2])
                    points = np.argwhere(active)*s
                    rc = index(active,factor)
                    c = codes[active]
                    for diag in (0,1):
                        coast = distance(points,segments(z,h,s,diag))
                        for year,counts in enumerate(cover):
                            wet = counts[rc]
                            want = coast<=1
                            # Four pixels meet at the terrain cell centre.
                            y,x = (v*step+step//2 for v in rc)
                            votes = sum(masks[year][y+dy,x+dx].astype(int)
                                        for dy in (-1,0) for dx in (-1,0))
                            mid.append((t,i,int((want & (votes<2)).sum()),
                                        int(bool(cut(Counter(c[want & (votes<2)]))))))
                            options = [wet<step**2, 2*wet<step**2, wet==0]
                            w = [width(c,coast,k) for k in options]
                            assert w[0]<=w[1]<=w[2]
                            assert (w[1]<=1)==bool(cut(Counter(c[want & options[1]])))
                            out.append((t,i,diag,year,int(want.sum()),
                                        *(int((want&k).sum()) for k in options),*w))
            print('grid',factor*15,tag,'100ka ranges over years and diagonals')
            a = np.array(out)
            for i in range(3):
                r = a[a[:,1]==i]
                centre = r[r[:,0]==100]
                near = [v for v in mid if v[:2]==(100,i)]
                print('centre majority count and link',sorted(set(v[2:] for v in near)))
                print('case',i,'cells, any, majority, whole, widths km',
                      *(f'{min(v):.3f}-{max(v):.3f}' for v in centre[:,4:].T))
                n = np.array([np.sum(q[:,8:]<=1,axis=0) for q in
                              (r[(r[:,2]==j)&(r[:,3]==y)] for j in range(2) for y in range(2))])
                print('dates linking four any, majority, whole',
                      *(f'{min(v)}-{max(v)}' for v in n.T),
                      'max cells with any non-ocean',int(max(r[:,5])))


if __name__=='__main__':
    main(Path(sys.argv[1]))

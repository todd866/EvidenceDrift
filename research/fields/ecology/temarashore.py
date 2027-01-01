"""Common access from three cave locations, static Moroccan shelf scenarios."""
from pathlib import Path
import sys
import numpy as np
from scipy import ndimage as ndi
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import dijkstra
import rasterio
from shelfarea import levels,R

# Contrebandiers, El Mnasra, Dar es-Soltan 1
SITES = np.array([[33+55/60+18.2/3600,-6-57/60-42.4/3600],
                  [33+55/60+40.9/3600,-6-57/60-13.3/3600],
                  [33+58/60+44/3600,-6-53/60-51/3600]])


def grid(path,factor):
    with rasterio.open(path/'m.tif') as ds:
        assert tuple(ds.bounds)==(-15,30,0,45)
        z = ds.read(1,window=((2520,2760),(1800,2040)))
    z = z.reshape(240//factor,factor,240//factor,factor).mean((1,3))
    step = np.pi*R*factor/(180*240)
    scale = np.array([step,step*np.cos(np.deg2rad(34))])
    sites = ((SITES-[34.5,-7.5])*[-1,1])*240/factor-.5
    return z,scale,sites


def ocean(z,h):
    seed = np.zeros_like(z,bool)
    seed[:,0] = z[:,0]<=h
    return ndi.binary_propagation(seed,mask=z<=h)


def paths(dry,scale,sites):
    idx = np.arange(dry.size).reshape(dry.shape)
    rows,cols = np.where(dry)
    start,offset = [],[]
    for y,x in sites:
        dist = np.hypot((rows-y)*scale[0],(cols-x)*scale[1])
        i = dist.argmin()
        start.append(idx[rows[i],cols[i]])
        offset.append(dist[i])
    edges = []
    for dy,dx in [(0,1),(1,0),(1,1),(1,-1)]:
        r,c = rows+dy,cols+dx
        ok = (r<dry.shape[0])&(c>=0)&(c<dry.shape[1])
        a,b,u,v = rows[ok],cols[ok],r[ok],c[ok]
        ok = dry[u,v]&dry[a,v]&dry[u,b]
        edges.append((idx[a[ok],b[ok]],idx[u[ok],v[ok]],
                      np.full(ok.sum(),np.hypot(dy*scale[0],dx*scale[1]))))
    a,b,w = map(np.concatenate,zip(*edges))
    graph = coo_matrix((w,(a,b)),shape=(dry.size,dry.size)).tocsr()
    d = dijkstra(graph,directed=False,indices=start).reshape(len(start),*dry.shape)
    return d+np.array(offset)[:,None,None],max(offset)


def cover(masks):
    # Minimum number of distinct work cells covering every snapshot.
    full = (1<<len(masks))-1
    codes = np.unique(sum(np.asarray(m,dtype=int)<<i for i,m in enumerate(masks)))
    best = {0:0}
    for code in codes:
        for old,n in list(best.items()):
            best[old|code] = min(best.get(old|code,len(masks)+1),n+1)
    return best.get(full,None)


def report(path):
    scenarios = levels(path)
    for factor in [1,2]:
        z,s,sites = grid(path,factor)
        now = ocean(z,0)
        print("arcsec",15*factor,"cell km",*np.round(s,4))
        for band in [1,2]:
            print("band",band,"ka h snap C E D CE CED dry_today km2_6km submerged_km2")
            costs = []
            for age,h in [(100,scenarios[100][1]),(100,scenarios[100][2])]+[
                    (a,scenarios[a][0]) for a in range(105,94,-1)]:
                dry = z>h
                shore = dry & (ndi.distance_transform_edt(~ocean(z,h),sampling=s)<=band)
                d,snap = paths(dry,s,sites)
                d[:,~shore] = np.inf
                common = d.max(0)
                reach = common<=6
                costs.append(common)
                assert not any(reach.take([0,-1],axis=i).any() for i in [0,1])
                vals = [snap,*d.min((1,2)),d[:2].max(0).min(),common.min(),
                        common[z>0].min(),reach.sum()*s.prod(),(reach&now).sum()*s.prod()]
                print(age,h,*(f"{v:.3f}" for v in vals))
            for budget in (5,6,7,8):
                hits = np.asarray(costs[2:])<=budget
                print("budget, dates reachable, dates with exposed option, min cells, min exposed cells",
                      budget,int(hits.any((1,2)).sum()),int((hits&(z>0)).any((1,2)).sum()),
                      cover(hits),cover(hits&(z>0)))
            masks = np.asarray(costs)<=6
            for op in [np.any,np.all]:
                area = op(masks[2:],axis=0)
                print(op.__name__,"km2, submerged km2",*(f"{v:.3f}" for v in
                      [area.sum()*s.prod(),(area&now).sum()*s.prod()]))


if __name__=="__main__":
    report(Path(sys.argv[1]))

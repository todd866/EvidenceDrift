"""Distance to a triangulated ocean boundary on the Temara relief grid."""
from pathlib import Path
import sys
import numpy as np
from scipy.spatial import cKDTree
from temarafamilies import H, inventory
from temarashore import SITES, grid, levels, ocean, paths
from shorecuts import audit, width


def segments(z,h,s,flip=False):
    # Marching triangles. At a saddle the choice of diagonal matters.
    wet = ocean(z,h)
    corners = np.array([[0,0],[0,1],[1,1],[1,0]])
    if flip:
        corners = np.roll(corners,1,axis=0)
    result = []
    for tri in [corners[[0,1,2]], corners[[0,2,3]]]:
        # Only vertices joining different wet/dry classes contribute.
        masks = np.stack([wet[y:y+len(z)-1,x:x+z.shape[1]-1] for y,x in tri])
        base = np.argwhere(masks.any(0)&~masks.all(0))
        v = base[:,None,:]+tri
        w = wet[tuple(v.transpose(2,0,1))]
        i,j = np.where(w!=np.roll(w,-1,axis=1))
        a,b = v[i,j],v[i,(j+1)%3]
        za,zb = z[tuple(a.T)],z[tuple(b.T)]
        # Ignore segments affected by disconnected flooded depressions.
        ok = ((za<=h)!=(zb<=h)).reshape(-1,2).all(1)
        good = np.repeat(ok,2)
        u = (h-za[good])/(zb[good]-za[good])
        result.append(((a[good]+u[:,None]*(b[good]-a[good]))*s).reshape(-1,2,2))
    return np.concatenate(result)


def distance(points,lines):
    a,b = lines[:,0],lines[:,1]
    d = b-a
    delta = points[:,None,:]-a
    denom = np.sum(d*d,axis=1)
    t = np.sum(delta*d,axis=2)/np.where(denom==0,1,denom)
    return np.linalg.norm(delta-np.clip(t,0,1)[:,:,None]*d,axis=2).min(1)


def mainland():
    import mpl_toolkits.basemap_data as m
    folder = Path(next(iter(m.__path__)))
    row = (folder/'gshhsmeta_f.dat').read_text().splitlines()[2].split()
    assert row[-1]=='1' and row[2]=='257365'
    xy = np.fromfile(folder/'gshhs_f.dat',dtype='<f4',count=int(row[2])*2,
                     offset=int(row[5])).reshape(-1,2).astype(float)
    lines = np.stack((xy[:-1],xy[1:]),axis=1)
    lo,hi = lines.min(1),lines.max(1)
    return lines[(lo[:,0]<-6.5)&(hi[:,0]>-7.5)&(lo[:,1]<34.5)&(hi[:,1]>33.5)]


def east_land(points,lines):
    # Ray from the open Atlantic east to each point, coordinates row, column.
    a,b = lines[:,0],lines[:,1]
    result = []
    for y,x in points:
        mask = (a[:,0]>y)!=(b[:,0]>y)
        u,v = a[mask],b[mask]
        cross = u[:,1]+(y-u[:,0])*(v[:,1]-u[:,1])/(v[:,0]-u[:,0])
        result.append(np.count_nonzero(cross<x)%2==1)
    return np.array(result)


def compare(path,z,s,sites,modern):
    water = levels(path)
    out = []
    for t in range(95,106):
        for i,h in enumerate(water[t]):
            dry = z>h
            d,offset = paths(dry,s,sites)
            assert offset<1
            codes = sum((d[j]<=5).astype(int)<<j for j in range(4))
            active = np.isin(codes,[c for c in range(16) if c.bit_count()>=2])
            points = np.argwhere(active)*s
            exposed = east_land(points,modern)
            # Check ray starts offshore throughout the small study area.
            assert np.all((points[:,0]/s[0]/len(z)>.35)&(points[:,0]/s[0]/len(z)<.7))
            for diag in (False,True):
                coast = distance(points,segments(z,h,s,diag))
                m = codes[active]
                within = coast<=1
                n,k,allcut,landcut,_ = audit(m[within],exposed[within])
                out.append((t,i,diag,n,k,allcut,landcut,width(m,coast,exposed)))
    for i in range(3):
        for diag in (False,True):
            rows = [r for r in out if r[1:3]==(i,diag)]
            widths = [v[-1] for v in rows]
            print('scenario',i,'diagonal',int(diag),'100ka shared/land/cut/landcut',*rows[5][3:7],
                  'dates connected/all submerged/connected on land',
                  sum(v[5]>0 for v in rows),sum(v[4]==0 for v in rows),sum(v[6]>0 for v in rows),
                  'count within 1.5',sum(v<=1.5 for v in widths),'width min/100/max',*(f'{v:.3f}' for v in (min(widths),widths[5],max(widths))))


def main(path):
    archived = inventory(path)
    local = np.array([SITES[0],SITES[1],H,SITES[2]])
    for factor in [1,2]:
        z,s,_ = grid(path,factor)
        modern = ((mainland()[:,:,::-1]-[34.5,-7.5])*[-1,1]*240/factor-.5)*s
        for tag,loc in [('papers',local),('inventory',archived)]:
            sites = (loc-[34.5,-7.5])*[-1,1]*240/factor-.5
            print(15*factor,tag,'C and E distances, centre and both diagonals in km')
            print("GSHHS",*(f"{v:.3f}" for v in distance(sites*s,modern)),east_land(sites*s,modern))
            for h in [0,-20,-30]:
                centre = cKDTree(np.argwhere(ocean(z,h))*s).query(sites[:2]*s)[0]
                print(h,*(f"{v:.3f}" for row in [centre]+[
                    distance(sites[:2]*s,segments(z,h,s,f)) for f in (False,True)] for v in row))
            compare(path,z,s,sites,modern)

if __name__=="__main__":
    main(Path(sys.argv[1]))

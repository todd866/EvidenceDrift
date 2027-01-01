"""Optimistic transfers on static terrain. Unsuitable for navigation."""
from hashlib import sha256
from pathlib import Path
import sys
import numpy as np
from scipy import ndimage as ndi
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import dijkstra

# South latitude, east longitude, Bird et al. supplementary table 1.
SITES=[(2.55,126.05),(3.45,127.35),(2.75,129.65)]
INTERIOR=[(3.4,126.6),(3.1,129.3)]
PIN='e3a867f603e09fc491b90e9172b79d58393bf6f6a0fe9c30bf2cda7266b8f2fd'


def routes(mask,s,starts,initial):
    # Virtual node connects to starting cells at supplied distances.
    idx=np.full(mask.shape,-1,int)
    y,x=np.where(mask)
    n=len(x)
    idx[y,x]=np.arange(n)
    assert starts.any() and mask[starts].all()
    edges=[(np.full(starts.sum(),n),idx[starts],initial[starts])]
    for dy,dx in [(0,1),(1,0),(1,1),(1,-1)]:
        a,b=y+dy,x+dx
        ok=(a<mask.shape[0])&(b>=0)&(b<mask.shape[1])
        i,j,u,v=y[ok],x[ok],a[ok],b[ok]
        k=mask[u,v]&mask[u,j]&mask[i,v]
        edges.append((idx[i[k],j[k]],idx[u[k],v[k]],np.full(k.sum(),np.hypot(dy*s[0],dx*s[1]))))
    a,b,w=map(np.concatenate,zip(*edges))
    graph=coo_matrix((w,(a,b)),shape=(n+1,n+1)).tocsr()
    out=np.full(mask.shape,np.inf)
    out[mask]=dijkstra(graph,directed=False,indices=n)[:n]
    return out


def coast_distance(water,s):
    # From a dry cell centre to the adjacent wet centre.
    d=np.full_like(water,np.inf)
    for k in (0,1):
        a,b=[slice(None)]*2,[slice(None)]*2
        a[k],b[k]=slice(1,None),slice(None,-1)
        a,b=tuple(a),tuple(b)
        d[a]=np.minimum(d[a],water[b]+s[k])
        d[b]=np.minimum(d[b],water[a]+s[k])
    return d


def chart(path,factor):
    import rasterio
    assert sha256(path.read_bytes()).hexdigest()==PIN
    with rasterio.open(path) as src:
        assert tuple(src.bounds)==(120,-15,135,0)
        z=src.read(1,window=((360,1200),(1200,2640)))
    z=z.reshape(840//factor,factor,1440//factor,factor).mean((1,3))
    scale=np.array([1,np.cos(np.radians(3.25))])*np.pi*6371/180*factor/240
    def cell(lat,lon):
        return np.array([lat-1.5,lon-125])*240/factor-.5
    i,j=np.ogrid[:z.shape[0],:z.shape[1]]
    def dist(site):
        y,x=cell(*site)
        return np.hypot((i-y)*scale[0],(j-x)*scale[1])
    return z,scale,list(map(dist,SITES)),[tuple(np.rint(cell(*p)).astype(int)) for p in INTERIOR]


def frontier(z,s,dist,interior,h,radius,k):
    land=z>h
    labels,_=ndi.label(land)
    island=labels[interior[k]]
    assert island>0
    dry=labels==island
    coast=dry & ~ndi.binary_erosion(land)
    wet=~land
    a,b=dist[k:k+2]
    # Permit the shortest straight exit from any point of the coast to the next disk.
    exit_distance=np.maximum(0,b-radius)
    trail=routes(dry,s,coast,exit_distance)
    offshore=routes(wet,s,wet & (a<=radius),np.zeros_like(z))
    sea=coast_distance(offshore,s)
    onward=routes(wet,s,wet & (b<=radius),np.zeros_like(z))
    boat=coast_distance(onward,s)
    ok=coast & np.isfinite(sea)
    return np.maximum(0,a[ok]-radius),sea[ok],trail[ok],boat[ok],b[coast].min()


def report(path):
    for factor in (1,2):
        args=chart(path,factor)
        for h,radius in [(-75,10),(-85,10),(-75,5),(-75,15)]:
            for k,days in enumerate((3,2)):
                direct,sea,trail,boat,near=frontier(*args,h,radius,k)
                print("arcsec level radius leg nearest_next_km min_direct min_sea",15*factor,h,radius,
                      4+2*k,*(f"{x:.2f}" for x in (near,direct.min(),sea.min())))
                delta=np.subtract(SITES[k],SITES[k+1])*args[1]*240/factor
                gap=np.linalg.norm(delta)-2*radius
                print("disk gap km",f"{gap:.3f}")
                print("net_mps mixed_km boat_km straight_floor_km then leg4 starts at 10 20 30 mixed and 20 boat")
                for speed in (.25,.35,.45,.55,.65,.8,1.0):
                    limit=speed*days*86.4
                    transfer=trail[sea<=limit].min(initial=np.inf)
                    starts=[4*max(0,4-int(np.ceil(transfer/v))) if np.isfinite(transfer) else 0
                            for v in (10,20,30)]
                    along=boat[sea<=limit].min(initial=np.inf)
                    lower=max(gap-limit,0)
                    assert min(transfer,along)+1e-6>=lower
                    starts.append(4*max(0,4-int(np.ceil(along/20))) if np.isfinite(along) else 0)
                    print(speed,*(f"{x:.2f}" for x in (transfer,along,lower)),*(starts if k==0 else []))
                print("minimum net m/s at transfer km 0 1 10 20 30 60 90 180")
                print(*(f"{sea[trail<=v].min(initial=np.inf)/(days*86.4):.4f}"
                        for v in (0,1,10,20,30,60,90,180)))


if __name__=="__main__":
    report(Path(sys.argv[1]))

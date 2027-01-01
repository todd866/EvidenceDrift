"""Smallest achievable longest leg between mainland components."""
from pathlib import Path
import sys
from hashlib import sha256
import numpy as np
from scipy import ndimage as ndi
from scipy.spatial import cKDTree
from scipy.sparse.csgraph import dijkstra
import rasterio
from tihama import inputs,STEP

RULES=[(0,0),(1,5),(10,10),(50,20)]
EXTENT=(41.5,45,11.75,14.5)


def load(root):
    _,levels=inputs(root)
    with rasterio.open(root/'ETOPO_2022_v1_15s_N15E030_surface.tif') as ds:
        z=ds.read(1,window=((120,780),(2760,3600)))
    assert z.shape==(660,840) and z.min()>-10000
    for line in (root/'spratt2016.txt').read_text().splitlines():
        v=line.split()
        if v and v[0].isdigit() and 66<=int(v[0])<=70:
            levels[int(v[0])]=[float(v[i]) for i in [3,1,4,5]]
    assert sorted(levels)==list(range(45,71))
    return z,levels


def graph(z,level,diagonal=False):
    a,n=ndi.label(z>=level,ndi.generate_binary_structure(2,2 if diagonal else 1))
    w,e=a[480,120],a[240,720]
    assert w and e and w!=e
    shore=(a>0)&ndi.binary_dilation(a==0,structure=np.ones((3,3)))
    ids=[w,e]+[i for i in range(1,n+1) if i not in (w,e)]
    y,x=np.nonzero(shore)
    lat=np.radians(14.5-(y+.5)/240)
    lon=np.radians(41.5+(x+.5)/240)
    xyz=6371*np.column_stack((np.cos(lat)*np.cos(lon),np.cos(lat)*np.sin(lon),np.sin(lat)))
    trees=[cKDTree(xyz[a[y,x]==i]) for i in ids]
    sizes=np.bincount(a.ravel(),weights=np.broadcast_to(
        STEP**2*np.cos(np.radians(14.5-(np.arange(len(z))[:,None]+.5)/240)),z.shape).ravel())[ids]
    peaks=ndi.maximum(z,a,ids)-level
    dist=np.zeros((n,n))
    ends={}
    # Query the larger component's tree with all smaller components at once.
    order=sorted(range(n),key=lambda i:-trees[i].n)
    for k,i in enumerate(order[:-1]):
        rest=order[k+1:]
        points=np.vstack([trees[j].data for j in rest])
        ds,nearest=trees[i].query(points)
        start=0
        for j in rest:
            end=start+trees[j].n
            p=start+ds[start:end].argmin()
            dist[i,j]=dist[j,i]=12742*np.arcsin(ds[p]/12742)
            ends[i,j]=trees[i].data[nearest[p]],points[p]
            ends[j,i]=ends[i,j][::-1]
            start=end
    return dist,ends,sizes,peaks


def solve(dist,allow):
    # Minimax relaxation followed by shortest total at the optimal bound.
    m=np.where(allow[:,None]&allow[None,:],dist,np.inf)
    best=m[0].copy()
    done=np.zeros(len(m),bool)
    while True:
        i=np.argmin(np.where(done,np.inf,best))
        if i==1:
            break
        done[i]=True
        best=np.minimum(best,np.maximum(best[i],m[i]))
    graph=np.where(m<=best[1],m,0.)
    total,prev=dijkstra(graph,indices=0,return_predecessors=True)
    path=[1]
    while path[-1]!=0:
        path.append(int(prev[path[-1]]))
    return best[1],total[1],path[::-1]


def route(g,rule):
    dist,_,size,peak=g
    keep=(size>=rule[0])&(peak>=rule[1])
    keep[:2]=True
    return solve(dist,keep)


def coords(p):
    x,y,z=p
    return np.degrees([np.arctan2(y,x),np.arcsin(z/6371)])


def main(root,out):
    import matplotlib.pyplot as plt
    z,levels=load(root)
    rows=[]
    print('level m, direct then longest leg km for',RULES)
    for level in sorted(set([0,-30,-40,-50,-55,-60,-65,-70,-75,-80,-85,-90,-95,-100,-105,-110,-115,-120,*levels[55]]),reverse=True):
        g=graph(z,level)
        rows.append([level,g[0][0,1]]+[route(g,r)[0] for r in RULES])
        print(*[f'{v:.2f}' for v in rows[-1]])
    fig,ax=plt.subplots(1,2,figsize=(10,4.7),layout='constrained')
    data=np.array(rows)
    for col,name,color in [(1,'Mainlands','#888888'),(3,'≥1 km² and ≥5 m','#00796b'),
                           (4,'≥10 km² and ≥10 m','#be570f'),(5,'≥50 km² and ≥20 m','#573481')]:
        ax[1].plot(data[:,0],data[:,col],'.-',label=name,color=color)
    ax[1].axhline(4,ls=':',color='k')
    ax[1].axvspan(levels[55][0],levels[55][2],color='#cedae3',alpha=.5)
    ax[1].set(xlabel='Sea level relative to today (m)',ylabel='Longest leg (km)',title='Effect of island eligibility')
    ax[1].legend(fontsize=8)
    level=levels[55][1]
    ax[0].imshow(z>=level,extent=EXTENT,cmap=plt.matplotlib.colors.ListedColormap(['#d0e7f2','#f6e5c4']),
                 interpolation='nearest',aspect=1.025)
    ax[0].contour(41.5+(np.arange(840)+.5)/240,14.5-(np.arange(660)+.5)/240,z,
                  levels=[0],colors='gray',linewidths=.55)
    for diag in [False,True]:
        g=graph(z,level,diag)
        for rule,color in zip(RULES,['#222222','#00796b','#be570f','#573481']):
            longest,total,path=route(g,rule)
            print('diagonal',diag,rule,'longest/sum',round(float(longest),2),round(float(total),2))
            if diag:
                continue
            for i,j in zip(path,path[1:]):
                start,end=map(coords,g[1][i,j])
                print(start.round(3),end.round(3),round(float(g[0][i,j]),2),
                      'landing km2/m',round(float(g[2][j]),2),round(float(g[3][j]),2))
                if rule in [RULES[1],RULES[2]]:
                    ax[0].plot(*zip(start,end),'.-',color=color,lw=2)
    g=graph(z,level)
    allowed=(g[2]>=1)&(g[3]>=5)
    sid=root/'ETOPO_2022_v1_15s_N15E030_surface_sid.tif'
    assert sha256(sid.read_bytes()).hexdigest()=='b5d60a38d3d8ecb0c0284bb15f0bc4aa8cfab19652040bf3cb1a0b63de38fafa'
    with rasterio.open(sid) as ds:
        assert ds.bounds==(30,0,45,15) and ds.shape==(3600,3600)
        source=ds.read(1,window=((120,780),(2760,3600)))
    labels,n=ndi.label(z>=level)
    order=[labels[480,120],labels[240,720]]
    order.extend(i for i in range(1,n+1) if i not in order)
    print('one island removed: area, new longest leg, highest cell today m, source ids/counts')
    for island in route(g,RULES[1])[2][1:-1]:
        keep=allowed.copy()
        keep[island]=False
        mask=labels==order[island]
        ids,counts=np.unique(source[mask],return_counts=True)
        print(f'{g[2][island]:.2f} {solve(g[0],keep)[0]:.2f} {z[mask].max():.1f}',ids,counts)
    print('ka then short and long: level, gaps km rules 1 and 2 (1 km², 10 km²)')
    for age in sorted(levels):
        row=[]
        for l in levels[age][1::2]:
            g=graph(z,l)
            row.extend([l,route(g,RULES[1])[0],route(g,RULES[2])[0]])
        print(age,*[f'{v:.2f}' for v in row])
    ax[0].text(42.46,13.28,'Africa')
    ax[0].text(42.73,13.64,'Arabia')
    ax[0].set(title='55 ka scenario at −72.26 m',xlabel='Longitude °E',ylabel='Latitude °N',
              xlim=(42.43,42.85),ylim=(13.21,13.71))
    fig.savefig(out,dpi=160)


if __name__=='__main__':
    main(Path(sys.argv[1]),sys.argv[2])

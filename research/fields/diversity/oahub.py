"""Sensitivity of the later West Eurasian ancestry gradient to geography and dates."""
from hashlib import sha256
from pathlib import Path
import sys
import numpy as np
import openpyxl
import rasterio
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import dijkstra

# Illustrative reference points, not identified settlements.
ANCHORS = {'Levant':(33,36),'Zagros':(33,48),'Gulf':(27,51),'Caspian':(36,52),
           'Arabia':(24,43),'Indus':(28,69),'Anatolia':(39,34),'Nile':(27,31)}


def read(root):
    for file,h in [('hub.xlsx','642f9ae591d7cd6b2fd94bc05842ad0463b98bd2401c39043cbda153eb96c3c1'),
                   ('earth.grd','bf61348f617ae6c3d6df4f71192362f6eae6861eccabaa0c0334bf3686de8ec9')]:
        assert sha256((root/file).read_bytes()).hexdigest()==h
    book = openpyxl.load_workbook(root/'hub.xlsx',read_only=True,data_only=True)
    def tab(i):
        return list(book['Supplementary Data '+str(i)].values)[3:]
    geo = {r[4]:r[1:4] for r in tab(2)}
    assert len(geo)==len(tab(2))
    scores = tab(11)
    assert len(set(r[0] for r in scores))==len(scores)==111
    data = np.array([(*geo[p],k,w) for p,_,k,_,w in scores])
    capacity = tab(14)
    book.close()
    with rasterio.open(root/'earth.grd') as ds:
        assert ds.shape==(1080,2160) and ds.bounds.left==-180 and ds.bounds.top==90
        grid = ds.read(1)*ds.scales[0]+ds.offsets[0]
    return data,capacity,grid


def arc(a,b):
    lat,lon = np.radians(a).T
    y,x = np.radians(b).T
    h = np.sin((lat[:,None]-y)/2)**2 + np.cos(lat[:,None])*np.cos(y)*np.sin((lon[:,None]-x)/2)**2
    return 12742*np.arcsin(np.sqrt(np.clip(h,0,1)))


def travel(samples,grid,sea,penalty,extra=None):
    # Half degree cells, 3 x 3 mean elevation, an eight-neighbour graph.
    z = grid.reshape(360,3,720,3).mean((1,3))[20:170,300:660]
    yy,xx = np.indices(z.shape)
    lat,lon = 79.75-yy*.5,-29.75+xx*.5
    coords = np.column_stack([lat.ravel(),lon.ravel()])
    land = z.ravel()>sea
    cand = np.where(land & (lat.ravel()>15)&(lat.ravel()<45)&
                    (lon.ravel()>25)&(lon.ravel()<75))[0]
    if extra is not None:
        assert penalty>0
        cand=np.unique(np.r_[cand,arc(extra,coords).argmin(1)])
    direct = arc(coords[cand],samples)
    if penalty==1:
        return coords[cand],direct,direct
    if penalty==0:
        from scipy.ndimage import label
        labels,_ = label(z>sea,np.ones((3,3)))
        mainland = labels.ravel()==labels[95,150]
        assert mainland.sum()>20000
        cand = cand[mainland[cand]]
        direct = arc(coords[cand],samples)
        costs = np.where(mainland,1.,np.inf)
    else:
        costs = np.where(land,1.,penalty)
    ids = np.arange(z.size).reshape(z.shape)
    edges = []
    for dy,dx in [(0,1),(1,-1),(1,0),(1,1)]:
        src = ids[(yy+dy<z.shape[0])&(xx+dx>=0)&(xx+dx<z.shape[1])]
        dst = src+dy*z.shape[1]+dx
        length = 6371*np.pi/360*np.hypot(dy,dx*np.cos(np.radians((coords[src,0]+coords[dst,0])/2)))
        edges.append((src,dst,length*(costs[src]+costs[dst])/2))
    s,t,w = map(np.concatenate,zip(*edges))
    graph = csr_matrix((w,(s,t)),shape=(z.size,z.size))
    nearest = np.argmin(arc(samples,coords),axis=1)
    if penalty==0:
        snap = arc(samples,coords[mainland])
        nearest = np.flatnonzero(mainland)[snap.argmin(1)]
        print('snapped over 100 km',int(sum(snap.min(1)>100)))
    paths = dijkstra(graph,directed=False,indices=nearest)[:,cand].T
    if penalty==0:
        paths[:,snap.min(1)>100] = np.nan
    return coords[cand],paths,direct


def corr(x,y,age=None):
    if age is not None:
        bins = np.digitize(age,[1,5001,10001,20001])
        x,y = x.copy(),y.copy()
        for b in np.unique(bins):
            j = bins==b
            x[:,j] -= x[:,j].mean(1,keepdims=True)
            y[j] -= y[j].mean()
    x = x-x.mean(1,keepdims=True)
    y = y-y.mean()
    return (x@y)/np.sqrt((x*x).sum(1)*(y@y))


def capacity_report(rows):
    bydate = {t:{r:m for r,y,m,_,_ in rows if y==t} for t in range(70,44,-2)}
    west = ['Anatolia','Arabia','Caucasus','Levant','Persian Plateau']
    print('model capacity, Plateau, leading region among five, leading among seven')
    for t,out in bydate.items():
        assert len(out)==7
        print(t,out['Persian Plateau'],max(west,key=out.get),max(out,key=out.get))
    for other in ['Anatolia','Arabia','Caucasus','Levant','North India','North Africa']:
        print('Plateau above',other,sum(d['Persian Plateau']>d[other] for d in bydate.values()))


def draw(c,raw,x,k,age,strict,target):
    import matplotlib.pyplot as plt
    from matplotlib.colors import LinearSegmentedColormap
    fig,axes = plt.subplots(2,2,figsize=(11,8))
    cmap = LinearSegmentedColormap.from_list('distance',['#186466','#9cc9bb','#f0e9d7'])
    fig.patch.set_facecolor('#fbfaf6')
    for ax,(title,j) in zip(axes.flat,[('All retained groups',strict),
                                       ('Dated groups',strict&(age>0)),
                                       ('Present-day groups',strict&(age==0)),
                                       ('Exclude the six oldest groups',strict&(age<20000))]):
        r = corr(x[:,j],k[j])
        dist = raw[:,j].min(1)
        r[dist>2000] = np.nan
        grid = np.full((60,100),np.nan)
        grid[((c[:,0]-15)*2).astype(int),((c[:,1]-25)*2).astype(int)] = np.nanmax(r)-r
        ax.set_facecolor('#dce5ed')
        ax.imshow(grid,cmap=cmap,extent=[25,75,15,45],origin='lower',vmin=0,vmax=.15,interpolation='nearest')
        ax.contour(np.arange(25.25,75,.5),np.arange(15.25,45,.5),grid,[.02],colors='white',linewidths=1.2)
        y,x0 = c[np.nanargmax(r)]
        ax.scatter(x0,y,color='#ffa63d',edgecolor='#2a2723',s=75,zorder=3)
        for label,(a,b) in list(ANCHORS.items())[:4]:
            ax.text(b-0.8 if label=='Zagros' else b,a,label,fontsize=8,ha='center',color='#162f36',
                    bbox=dict(facecolor='white',alpha=.78,edgecolor='none',pad=.55))
        ax.set_title(f'{title}   ·   n = {sum(j)}   ·   peak r = {np.nanmax(r):.2f}',loc='left',size=11)
        ax.tick_params(length=0,labelsize=8)
        ax.set_xticks([30,40,50,60,70])
        for edge in ax.spines.values():
            edge.set_visible(False)
    fig.subplots_adjust(left=.05,right=.97,bottom=.13,top=.88,hspace=.22,wspace=.10)
    fig.text(.05,.94,'Where does the ancestry gradient fit best?',fontsize=20,weight='bold',color='#183832')
    fig.text(.05,.073,'Orange marks each maximum. White traces a drop of 0.02 in correlation. Dark green is a closer fit within each panel.',size=10)
    fig.text(.05,.04,'Longitude °E and latitude °N. Illustrative −80 m threshold, water cost ×5. Blue lies outside the search. No site is inferred.',size=10)
    fig.savefig(target,dpi=125)
    plt.close(fig)


def report(root,target):
    data,cap,grid = read(root)
    age,lat,lon,k,w = data.T
    strict = w>.75
    print('age groups',np.bincount(np.digitize(age[strict],[1,5001,10001,20001])).tolist(),
          'oldest',int(max(age[strict])))
    print('reference order',*ANCHORS)
    for sea,penalty in [(-80,1),(-80,5),(-80,50),(-80,0),(-50,5),(-100,5)]:
        c,x,raw = travel(data[:,1:3],grid,sea,penalty)
        print('sea',sea,'water factor',penalty)
        # Compare reference locations at nearest candidate above threshold.
        pick = arc(np.array(list(ANCHORS.values())),c).argmin(1)
        if penalty==5:
            print('reference offsets km',np.rint(arc(np.array(list(ANCHORS.values())),c).min(1)).astype(int).tolist())
        sets = [('all',strict),('age-adjusted',strict),('over5k',strict&(age>5000)),
                ('dated',strict&(age>0)),('modern',strict&(age==0)),
                ('under20k',strict&(age<20000)),('relaxed',w>.5)]
        for label,j in sets:
            j = j & np.isfinite(x[0])
            valid = raw[:,j].min(1)<=2000
            r = corr(x[:,j],k[j],age[j] if label=='age-adjusted' else None)
            best = np.where(valid,r,-np.inf).argmax()
            band = c[valid&(r>=r[best]-.02)]
            print(label,int(j.sum()),'peak %.3f at %.2f %.2f'%(r[best],*c[best]),
                  'span lat/lon %.1f %.1f'%tuple(np.ptp(band,axis=0)),
                  'anchors',*['%.3f'%v for v in r[pick]])
        if sea==-80 and penalty==5:
            draw(c,raw,x,k,age,strict,target)
            for size in (5,10,20):
                ids = np.floor(lat/size)*100+np.floor(lon/size)
                contrasts = []
                for block in np.unique(ids[strict]):
                    j = strict & (ids!=block)
                    rr = corr(x[pick][:,j],k[j])
                    contrasts.append([rr[1]-rr[0],rr[2]-rr[1]])
                print('block',size,len(contrasts),'Zagros minus Levant, Gulf minus Zagros ranges',
                      *['%.3f..%.3f'%(min(v),max(v)) for v in zip(*contrasts)])
            diffs = []
            for i in np.flatnonzero(strict):
                j = strict & (np.arange(len(k))!=i)
                rr = corr(x[pick][:,j],k[j])
                diffs.append(rr[1]-rr[0])
            print('leave one out Zagros minus Levant %.4f %.4f'%(min(diffs),max(diffs)))
    capacity_report(cap)


if __name__=='__main__':
    report(Path(sys.argv[1]),sys.argv[2])

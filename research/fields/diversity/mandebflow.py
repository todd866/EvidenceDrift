"""Periodic straight-track scenarios on a fixed chain of Red Sea landings."""
import sys
from pathlib import Path
import numpy as np
from scipy import ndimage as ndi
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import dijkstra
from mandebgap import load,graph,route,coords,STEP,RULES

PERIOD=12.42
INF=10**7


def pixel(p):
    x,y=coords(p)
    return int((14.5-y)*240),int((x-41.5)*240)


def walk(labels,a,b):
    # Four-way distances, matching the land connectivity in the gap study.
    mask=labels==labels[a]
    assert mask[b] and labels[a]
    ids=np.full(mask.shape,-1,int)
    ids[mask]=np.arange(mask.sum())
    edges=[]
    for axis in [0,1]:
        pairs=mask & np.roll(mask,-1,axis)
        pairs.swapaxes(axis,0)[-1]=False
        y,x=np.where(pairs)
        assert np.all(y<len(mask)-1) and np.all(x<mask.shape[1]-1)
        w=STEP*np.cos(np.radians(14.5-(y+.5)/240)) if axis else np.full(len(y),STEP)
        edges.append((ids[y,x],ids[y+(axis==0),x+(axis==1)],w))
    i,j,w=[np.concatenate(v) for v in zip(*edges)]
    g=coo_matrix((w,(i,j)),shape=(mask.sum(),)*2).tocsr()
    return float(dijkstra(g,indices=ids[a],directed=False)[ids[b]])


def geometry(root,rule):
    z,levels=load(root)
    level=levels[55][1]
    labels,_=ndi.label(z>=level)
    g=graph(z,level)
    path=route(g,rule)[2]
    legs=[]
    walks=[]
    for i,j in zip(path,path[1:]):
        a,b=g[1][i,j]
        if legs:
            walks.append(walk(labels,last,pixel(a)))
        last=pixel(b)
        x,y=coords(a)
        u,v=coords(b)
        heading=np.arctan2((u-x)*np.cos(np.radians((y+v)/2)),v-y)
        legs.append((g[0][i,j],heading))
    return np.array(legs),np.array(walks)


def duration(leg,amp,speed,n,cap,axis):
    km,bearing=leg
    dt=PERIOD/n
    steps=int(np.floor(cap/dt))
    tide=amp*np.sin(2*np.pi*(np.arange(n+steps)+.5)/n)
    along=tide*np.cos(axis-bearing)
    square=speed**2-(tide*np.sin(axis-bearing))**2
    progress=along+np.sqrt(np.maximum(square,0))
    advance=np.where((square>=0)&(progress>1e-10),progress*3.6*dt,-1e4)
    cum=np.r_[0,np.cumsum(advance)]
    ix=np.arange(n)
    out=np.full(n,INF)
    for k in range(1,steps+1):
        ok=(out==INF)&(cum[ix+k]-cum[ix]>=km)
        out[ok]=k
    return out


def schedule(times,transfers,wait):
    # Minimise remaining trip time at each departure phase, backwards.
    n=len(times[0])
    result=times[-1].copy()
    phase=np.arange(n)
    for leg,land in zip(times[-2::-1],transfers[::-1]):
        future=np.minimum.reduce([np.roll(result,-w)+w for w in range(wait+1)])
        result=np.minimum(INF,leg+land+future[(phase+leg+land)%n])
    return result


def trips(geometry,amp=.5,speed=.5,axis=-30,cap=3,n=300,pace=4,turn=1):
    legs,walks=geometry
    dt=PERIOD/n
    rev=legs[::-1]+[0,np.pi]
    times=np.array([duration(l,amp,speed,n,cap,np.radians(axis)) for l in np.vstack((legs,rev))])
    land=np.ceil(walks/pace/dt).astype(int)
    transfers=np.r_[land,int(np.ceil(turn/dt)),land[::-1]]
    return times,transfers


def stats(x):
    finite=x[x<INF]
    return (len(finite),round(float(finite.min()*PERIOD/len(x)),2) if finite.size else None)


def evaluate(g,**kw):
    times,land=trips(g,**kw)
    n=times.shape[1]
    k=len(times)//2
    a,b=times[:k],times[k:]
    print('leg %',np.round(100*(times<INF).mean(axis=1),1))
    out=[]
    for h in [0,.5,1,2,4,PERIOD]:
        w=int(h*n/PERIOD+1e-8)
        out.append([schedule(a,land[:k-1],w),schedule(b,land[k:],w),schedule(times,land,w)])
        print(h,*map(stats,out[-1]))
    return np.array(out)


def shifts(g):
    # Local phase offsets paired in both directions. Each column represents
    # a departure bin, each row a separate tide scenario.
    times,land=trips(g)
    n=times.shape[1]
    k=len(times)//2
    rng=np.random.default_rng(55000)
    for lag in [0,24,72,150]:
        offset=rng.integers(-lag,lag+1,size=(k,128,1))
        offset=np.concatenate([offset,offset[::-1]])
        shifted=times[np.arange(2*k)[:,None,None],(np.arange(n)+offset)%n]
        for w in [48,96]:
            result=shifted[-1]
            for t,walktime in zip(shifted[-2::-1],land[::-1]):
                # Sliding minimum of future arrival times over legal waits.
                from scipy.ndimage import minimum_filter1d
                line=np.concatenate([result,result[:,:w]],axis=1)+np.arange(n+w)
                best=minimum_filter1d(line,w+1,axis=1)[:,w//2:w//2+n]-np.arange(n)
                phase=(np.arange(n)+t+walktime)%n
                result=np.minimum(INF,t+walktime+np.take_along_axis(best,phase,axis=1))
            feasible=result.min(axis=1)<INF
            q=np.quantile(result[feasible].min(axis=1)*PERIOD/n,[.1,.5,.9]) if feasible.any() else []
            print('lag,wait bins',lag,w,'feasible',feasible.sum(),'of 128, hours',np.round(q,2))
            if lag==0:
                assert np.array_equal(result[0],schedule(times,land,w))


def drift():
    # Table 2, rows ordered by simulation. Counts and mean days for
    # particles within 500 m, not observed human passages.
    a=np.array([20,34,28,11,18,22,20,3,3,4,3,19,28])
    b=np.array([19,8,6,18,11,9,20,7,6,5,10,20,10])
    ta=[4.33,3.58,3.83,3.43,3.92,4.02,4.21,3.83,3.37,4.17,4.80,2.88,4.02]
    tb=[3.09,3.35,4.80,3.11,3.46,3.93,3.48,4.61,4.58,4.38,3.84,3.58,3.12]
    assert (a+b).tolist()==[39,42,34,29,29,31,40,10,9,9,13,39,38]
    for count,t in [(a,ta),(b,tb)]:
        print('count /1300, %, max /100, days weighted/unweighted',
              count.sum(),round(float(count.mean()),3),count.max(),
              round(float(np.average(t,weights=count)),3),round(float(np.mean(t)),3))
    print('both /2600, peak /200',sum(a+b),max(a+b))


def main(root,out):
    drift()
    import matplotlib.pyplot as plt
    fig,axes=plt.subplots(1,2,figsize=(10,4.4),layout='constrained')
    for rule in RULES[1:]:
        g=geometry(root,rule)
        print('rule',rule,'km and bearings',np.round(np.degrees(g[0][:,1]),1),g[0][:,0].round(2),
              'walks',g[1].round(2),'sum',round(float(sum(g[1])),2))
        print('wait h, outward, return alone, both (launch bins, best h)')
        res=evaluate(g)
        if len(g[0])>1:
            shifts(g)
        axes[0].plot([0,.5,1,2,4,PERIOD],100*(res[:,2]<INF).mean(axis=1),'o-',label=f'{len(g[0])} legs each way')
    g=geometry(root,RULES[1])
    for n in [150,600]:
        print('resolution',n)
        evaluate(g,n=n)
    print('amplitude, axis, speed, cap, pace, minimum round time h for 0/1/4/full wait')
    for amp in [0,.2,.4,.5,.6,.8,1.]:
        for axis,speed,cap,pace in [(-30,.5,3,4),(0,.5,3,4),(-60,.5,3,4),(-30,.35,3,4),
                                    (-30,.75,3,4),(-30,.5,5,4),(-30,.5,3,2)]:
            t,l=trips(g,amp,speed,axis,cap,pace=pace)
            values=[stats(schedule(t,l,w))[1] for w in [0,24,96,300]]
            print(amp,axis,speed,cap,pace,*values)
    axes[0].set(xlabel='Maximum wait per stop (hours)',ylabel='Departure phases allowing return (%)',
                title='Same route in both directions',ylim=(-3,105))
    axes[0].legend()
    times,land=trips(g)
    grid=np.array([schedule(times,land,w) for w in range(0,151,2)])
    im=axes[1].imshow(np.where(grid<INF,grid*PERIOD/300,np.nan),origin='lower',aspect='auto',
                      extent=(0,PERIOD,0,PERIOD/2),cmap='viridis_r')
    axes[1].set(xlabel='Initial tide phase (hours)',ylabel='Maximum wait per stop (hours)',
                title='Six legs each way • white means no schedule')
    fig.colorbar(im,ax=axes[1],label='Round trip (hours)')
    fig.savefig(out,dpi=160)


if __name__=='__main__':
    main(Path(sys.argv[1]),sys.argv[2])

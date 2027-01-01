"""Paired simulations of continuing practice in 24 inland districts."""
from pathlib import Path
import sys
import numpy as np
from shorechain import districts, paths, three
from shelfarea import grid, ocean, field, levels

N=24
MASK=(1<<N)-1
RULES=('fixed','step','redraw')
MODES=('ever','home','split','extra','closed','strong','variable')


def terrain(root):
    z,w,step=grid(root)
    now=ocean(z,0)
    cols=np.any(w>0,axis=0)
    hs=levels(root)
    out=[]
    for series in (0,1,2):
        data=[]
        for t in range(105,94,-1):
            land,lost,d=field(z,hs[t][series],now,step)
            band=w*(land & (d<=1))
            data.append([a.sum(axis=0)[cols] for a in (band,band*lost)])
        q,n=districts(*np.stack(data,axis=1),60)
        assert q.shape==(11,N) and n==N
        out.append(q)
    return np.array(out)


def send(x,stay,east,west,closed=False):
    # A blocked outward lesson is kept in its home district.
    right=1<<(N-1)
    left=1
    if closed:
        for i in range(4,N,4):
            right|=1<<(i-1)
            left|=1<<i
    e=x&east
    w=x&west
    return ((x&stay)|(e&right)|(w&left)|((e&(MASK^right))<<1)|((w&(MASK^left))>>1))


def evolve(x,coins):
    a,b,c,d,e,f=coins
    # a, b and the remaining bits are independent fair masks.
    carry=a|b
    return np.stack((x[0],x[1]&carry,
                     send(x[2],a,(MASK^a)&b,(MASK^a)&(MASK^b)),
                     send(x[3],carry,c&d,e&f),
                     send(x[4],carry,c&d,e&f,True),
                     send(x[5],carry,c,e),
                     send(x[6],a,c&d,e&f)))


def simulate(q,count,seed):
    rng=np.random.default_rng(seed)
    loc=np.tile(rng.integers(N,size=count),(3,1))
    x=np.zeros((len(MODES),3,count),dtype=np.uint32)
    weights=np.ones((len(q),3,count))
    for t in range(15):
        if t:
            coins=rng.integers(MASK+1,size=(6,count),dtype=np.uint32)
            x=evolve(x,coins)
        if t<11:
            if t:
                loc[1]=np.clip(loc[1]+2*rng.integers(2,size=count)-1,0,N-1)
                loc[2]=rng.integers(N,size=count)
            weights*=q[:,t,loc]
            direct=rng.integers(2,size=count,dtype=np.uint32)
            x|=direct<<loc.astype(np.uint32)
        if t in (10,11,14):
            yield t-10,np.bitwise_count(x),weights


def estimate(arr):
    return f'{arr.mean():.6f} {arr.std(ddof=1)/np.sqrt(arr.size):.6f}'


def run(root):
    q=terrain(root)
    count=200000
    print('paired draws',count,'seed',19381)
    print('lag mode itinerary mean_active p_any p_three joint joint_mcse conditional_three')
    for lag,y,w in simulate(q,count,19381):
        if lag==0:
            for j,rule in enumerate((0,'step',1)):
                for s in range(3):
                    a=w[s,j]
                    b=a*(y[0,j]>=3)
                    for arr,exact in ((a,paths(q[s],rule)[0]),(b,three(q[s],rule,.5))):
                        assert abs(arr.mean()-exact)<6*arr.std()/np.sqrt(count)+1e-10
            print('exact no-loss comparisons within six simulation SE')
        assert np.all(y[3]>=y[1]) and np.all(y[5]>=y[3])
        for i,mode in enumerate(MODES):
            for j,rule in enumerate(RULES):
                n=y[i,j]
                joint=w[0,j]*(n>=3)
                print(lag,mode,rule,f'{n.mean():.5f} {(n>0).mean():.6f} {(n>=3).mean():.6f}',
                      estimate(joint),f'{joint.mean()/w[0,j].mean():.6f}')
        for j,rule in enumerate(RULES):
            print('lag rule paired split-minus-variable joint SE',lag,rule,
                  estimate(w[0,j]*((y[2,j]>=3).astype(float)-(y[6,j]>=3))))
        for s in range(3):
            for i,mode in enumerate(MODES):
                z=w[s]*(y[i]>=3)
                print('lag level mode joint fixed step redraw step-minus-redraw SE fixed-minus-step SE',
                      lag,s,mode,*(f'{v:.6f}' for v in z.mean(axis=1)),estimate(z[1]-z[2]),estimate(z[0]-z[1]))


if __name__=='__main__':
    run(Path(sys.argv[1]))

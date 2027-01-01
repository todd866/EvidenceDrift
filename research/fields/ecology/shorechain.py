"""District persistence, shore visibility and inland contacts, with fixed date marginals."""
from pathlib import Path
from itertools import combinations
import sys
import numpy as np
from shelfarea import grid, ocean, field, levels


def update(p,reset):
    if reset=='step':
        # Move one sector left/right with equal probability. Reflect by staying at edges.
        return (np.c_[p[:,0],p[:,:-1]]+np.c_[p[:,1:],p[:,-1]])/2
    return (1-reset)*p+reset*p.mean(axis=1,keepdims=True)


def trace(loss,reset,weights):
    p=np.ones_like(weights,dtype=float)/loss.shape[1]
    for q in loss:
        p=update(p,reset)*q*weights
    return p.sum(axis=1)


def paths(loss,reset,contact=0):
    """Probability of no surviving site and joint expectation of distinct contacts."""
    n=loss.shape[1]
    avoid=np.ones((n+1,n))
    avoid[np.arange(n),np.arange(n)]-=contact
    total=trace(loss,reset,avoid)
    return total[-1],sum(total[-1]-total[:-1])


def three(loss,reset,contact):
    """Joint probability of complete site loss and at least three hosts."""
    n=loss.shape[1]
    assert n>=3
    # Probability all successful contacts are in each allowed subset.
    masses=[]
    for k in range(3):
        subsets=list(combinations(range(n),k))
        w=np.full((len(subsets),n),1.-contact)
        for i,subset in enumerate(subsets):
            w[i,list(subset)]=1
        masses.append(trace(loss,reset,w).sum())
    none=masses[0]
    one=masses[1]-n*none
    two=masses[2]-n*(n-1)/2*none-(n-1)*one
    result=paths(loss,reset)[0]-none-one-two
    assert result>=-1e-10
    return 0. if abs(result)<1e-12 else result


def summarize(loss,reset):
    missing,_=paths(loss,reset)
    visible=(1-loss.mean(axis=1)).sum()
    contacts=[]
    for contact in (.1,.5):
        _,joint=paths(loss,reset,contact)
        _,allhosts=paths(np.ones_like(loss),reset,contact)
        contacts.extend((allhosts,joint/missing if missing else np.nan))
    return (missing,visible,visible/(1-missing) if missing<1 else np.nan,*contacts)


def districts(area,lost,width,shift=0):
    # Shift internal boundaries and crop partial districts at both ends.
    end=shift+((area.shape[1]-shift)//width)*width
    def aggregate(x):
        return x[:,shift:end].reshape(len(x),-1,width).sum(axis=2)
    a=aggregate(area)
    valid=np.all(a>0,axis=0)
    return aggregate(lost)[:,valid]/a[:,valid],len(valid)


def run(root):
    print('grid_arcsec level_column radius_km width_deg offset_deg used total reset all_lost mean_dry dry_if_any hosts10 hosts10_if_lost hosts50 hosts50_if_lost')
    hs=levels(root)
    for factor,series in [(1,0),(1,1),(1,2),(2,0)]:
        z,w,step=grid(root,factor)
        now=ocean(z,0)
        cols=np.any(w>0,axis=0)
        data={1:[],2:[]}
        for t in range(105,94,-1):
            land,lost,d=field(z,hs[t][series],now,step)
            for radius in data:
                band=w*(land & (d<=radius))
                data[radius].append([(m.sum(axis=0))[cols] for m in (band,band*lost)])
        for radius,arr in data.items():
            for width,shift in [(60,0),(60,30),(30,0),(120,0)]:
                q,n=districts(*np.stack(arr,axis=1),width//factor,shift//factor)
                assert q.shape[0]==11 and q.shape[1]>0 and np.all((0<=q)&(q<=1))
                for reset in (0,.25,1):
                    print(15*factor,series,radius,width/240,shift/240,q.shape[1],n,reset,
                          *(f'{x:.6f}' for x in summarize(q,reset)))
                for contact in (.1,.5):
                    print('joint',15*factor,series,radius,width/240,shift/240,contact,
                          *(f'{three(q,rule,contact):.6f}' for rule in ('step',.25,1)))
                if (factor,series,radius,width,shift)==(1,0,1,60,0):
                    for rule in (0,'step',.25,1):
                        for contact in (.1,.5):
                            joint=three(q,rule,contact)
                            print('reach rule contact missing mean_hosts_if_missing three_joint three_if_missing three_all',
                                  rule,contact,*(f'{v:.6f}' for v in (
                                  paths(q,rule)[0],paths(q,rule,contact)[1]/paths(q,rule)[0],
                                  joint,joint/paths(q,rule)[0],three(np.ones_like(q),rule,contact))))
                    print('per-date mean loss',*(f'{x:.6f}' for x in q.mean(axis=1)))
                    print('per-district complete loss',*(f'{x:.6f}' for x in q.prod(axis=0)))
                    for detection in (.1,.5):
                        for reset in (0,1):
                            v=summarize(1-detection*(1-q),reset)
                            print('conditional detection',detection,reset,*(f'{x:.6f}' for x in v))
                    for reset in (0,1):
                        v=[paths(np.delete(q,j,axis=1),reset)[0] for j in range(q.shape[1])]
                        print('drop district',reset,f'{min(v):.6f}',f'{max(v):.6f}')


if __name__=='__main__':
    run(Path(sys.argv[1]))

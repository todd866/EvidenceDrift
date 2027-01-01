"""Which shelter agreements matter when visits vary by destination?"""
from pathlib import Path
import sys
import numpy as np
from scipy import ndimage as ndi
from temarafamilies import H, inventory
from temarashore import SITES, grid, levels, paths, ocean

LINKS = ((0,2),(0,3),(1,2),(1,3))


def masks(d,budget=5):
    near = d<=budget
    base = near & near[[1,0,3,2]]
    extra = np.zeros((4,*near.shape),bool)
    for k,(i,j) in enumerate(LINKS):
        extra[k,[i,j]] = near[i] & near[j]
    return near,base,extra & ~base


def weights(d,near,rate):
    w = np.zeros_like(d,dtype=float)
    w[near] = np.exp2(-rate*d[near])
    return w/w.sum(1,keepdims=True)


def floor(diff,near,r):
    # Independent weights between 1 and r at each reachable home-cell.
    # A minimum uses r on negative cells and 1 on positive ones.
    pos = (diff>0).sum(-1)
    neg = (diff<0).sum(-1)
    same = near.sum(-1)-pos-neg
    a = pos-r*neg
    return (a/(pos+r*neg+np.where(a>0,r,1)*same)).mean(-1)


def measure(d,verbose=False):
    near,base,extra = masks(d)
    assert near.any(1).all()
    diff = extra[2].astype(int)-extra
    rival = diff[[0,1,3]]
    # H's benefit less M's, keeping their own denominators.
    imbalance = extra[2].astype(int)
    imbalance[1] *= -1
    bounded = np.array([[floor(rival,near,r).min(),4*floor(imbalance,near,r)]
                        for r in (1,2,4,10,100)])
    if verbose:
        print("new destinations by link CH CD MH MD, homes C M H D")
        print(extra.sum(-1))
        print("shortest km from home with no requirement, local, then CH CD MH MD")
        for a in [near,base,*[base|x for x in extra]]:
            print(*(f"{v:.3f}" for v in np.where(a,d,np.inf).min(1)))
        print("bounded floors pp for MH advantage and H minus M")
        print(np.round(100*bounded,3))
    scores = []
    for rate in (0,1,2,4):
        w = weights(d,near,rate)
        gain = (extra*w).sum(-1)
        scores.append([*gain.mean(1),*gain[2,1:3]])
        if verbose:
            print("rate",rate,"gain pp CH CD MH MD and own MH gain M H",
                  *(f"{v*100:.3f}" for v in scores[-1]))
    shorter = np.where(base,d,np.inf).min(1)>np.where(base|extra[2],d,np.inf).min(1)+1e-8
    return bounded,np.array(scores),shorter,not (rival<0).any()


def report(path):
    archive = inventory(path)
    published = np.array([SITES[0],SITES[1],H,SITES[2]])
    scenarios = levels(path)
    results = []
    sweep = []
    uneven = []
    witness = False
    for factor in (1,2):
        z,s,_ = grid(path,factor)
        for tag,loc in [('papers',published),('inventory',archive)]:
            sites = (loc-[34.5,-7.5])*[-1,1]*240/factor-.5
            for t in range(95,106):
                for i,h in enumerate(scenarios[t]):
                    dry = z>h
                    shore = dry & (ndi.distance_transform_edt(~ocean(z,h),sampling=s)<=1)
                    d,offset = paths(dry,s,sites)
                    assert offset<1
                    check = []
                    v = d[:,shore]
                    flags = []
                    for i in range(4):
                        for b in (4,6):
                            limits = np.full((4,1),5)
                            limits[i] = b
                            _,_,e = masks(v,limits)
                            flags.append((e & ~e[2]).any())
                            if i==1 and b==4 and flags[-1] and not witness:
                                k,u,x = np.argwhere(e & ~e[2])[0]
                                print("M 4 witness",tag,factor,t,"sea",round(float(h),2),"link index",k,"home",u,"km",*(f"{y:.3f}" for y in v[:,x]))
                                witness = True
                    uneven.append(flags)
                    for budget in (4,5,6,7,8,9,10):
                        near,_,extra = masks(d[:,shore],budget)
                        outside = (extra & ~extra[2]).any()
                        strict = (extra[2] & ~extra[[0,1,3]]).any(axis=(1,2)).all()
                        gap = ((near[1:] & ~near[:-1]).sum(0)+near[0]>1).any()
                        _,_,land = masks(d[:,dry],budget)
                        landloss = (land & ~land[2]).any()
                        check.append([near.any(1).all(),outside,strict and not outside,gap,landloss])
                    sweep.append(check)
                    results.append(measure(d[:,shore],(tag,factor,t,i)==('papers',1,100,0)))
    print("dry rival at 6 km by papers15 inventory15 papers30 inventory30",*np.array(sweep)[:,2,4].reshape(4,33).sum(1))
    for k,row in enumerate(np.sum(sweep,axis=0),4):
        print(k,"km active, rival adds unique option, MH strict superset of each, gaps, dry rival",*row)
    print("rival option when only one budget changes C M H D each 4 then 6",*np.sum(uneven,axis=0))
    b,scores,short,dominant = map(np.array,zip(*results))
    print(len(results),"maps, cellwise dominance",dominant.sum(),"shorter",*short.sum(0))
    for r,a in zip((1,2,4,10,100),b.transpose(1,0,2)):
        print("ratio",r,"positive floors",*(a>1e-10).sum(0),"negative",*(a< -1e-10).sum(0),
              "min pp",*(f"{100*x:.3f}" for x in a.min(0)))
    for rate,a in zip((0,1,2,4),scores.transpose(1,0,2)):
        print("rate",rate,"MH best",sum(a[:,2]>a[:,[0,1,3]].max(1)),
              "H gains more",sum(a[:,5]>a[:,4]),
              "mean gains pp",*(f"{100*x:.3f}" for x in a.mean(0)))


if __name__ == "__main__":
    report(Path(sys.argv[1]))

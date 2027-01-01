"""Access to alternative shelters after reaching a work cell near Temara."""
from pathlib import Path
import sys
import numpy as np
from scipy import ndimage as ndi
from temarafamilies import H, inventory
from temarashore import SITES, grid, levels, paths, ocean

# C M H D. Each involution is an exclusive reciprocal agreement.
PAIRS = ((1,0,3,2), (2,3,0,1), (3,2,1,0))


def outcomes(d, budget):
    # Each row represents a different home. Each column is one shore cell.
    near = d <= budget
    count = near.sum(axis=1)
    def share(m):
        return (near & m).sum(axis=1)/np.maximum(1,count)
    any_host = share(near.sum(axis=0)>=2)
    two_hosts = share(near.sum(axis=0)>=3)
    pairs = [share(near[list(order)]) for order in PAIRS]
    # Shock closes both C and M or both H and D, whichever includes home.
    across = np.stack([near[2:].any(0)]*2 + [near[:2].any(0)]*2)
    block = share(across)
    return np.array([any_host, two_hosts, *pairs, block, count>0])


def extensions(d, budget):
    near = d <= budget
    backup = near[list(PAIRS[0])]
    counts = np.maximum(1,near.sum(1))
    for i,j in ((0,2),(0,3),(1,2),(1,3)):
        shared = near[i] & near[j]
        gain = sum((shared & ~backup[h]).sum()/counts[h] for h in (i,j))/4
        block = sum(shared.sum()/counts[h] for h in (i,j))/4
        yield gain, block


def report(path):
    archive = inventory(path)
    published = np.array([SITES[0],SITES[1],H,SITES[2]])
    scenarios = levels(path)
    for factor in (1,2):
        z,s,_ = grid(path,factor)
        for tag,loc in [('papers',published),('inventory',archive)]:
            sites = (loc-[34.5,-7.5])*[-1,1]*240/factor-.5
            extra = {k:[] for k in (4,5,6)}
            out = {k:[] for k in (4,5,6)}
            for t in range(95,106):
                for i,h in enumerate(scenarios[t]):
                    dry = z>h
                    shore = dry & (ndi.distance_transform_edt(~ocean(z,h),sampling=s)<=1)
                    d,offset = paths(dry,s,sites)
                    assert offset<1
                    for k in out:
                        v = d[:,shore]
                        a = outcomes(v,k)
                        out[k].append(a)
                        extra[k].append(list(extensions(v,k)))
                        if (t,i,k)==(100,0,5):
                            print("added tie normal gain and block coverage CH CD MH MD",
                                  *(f"{x:.5f}" for x in np.ravel(extra[k][-1])))
                            near = v<=k
                            agreement = near[list(PAIRS[0])].copy()
                            agreement[1] |= near[2]
                            agreement[2] |= near[1]
                            print("CM HD MH returns",*(near & agreement).sum(1))
                            print("100 ka means",*(f"{x:.5f}" for x in a.mean(1)))
                            print(tag,15*factor,"100 ka cells",*(v<=k).sum(1))
                            print("all double CM CH CD block active, percent per home C M H D")
                            for row in a:
                                print(*(f"{100*x:.1f}" for x in row))
            for k,values in out.items():
                for name,r in zip(("single","block"),np.moveaxis(extra[k],2,0)):
                    print(k,name,"best tie counts including ties CH CD MH MD",
                          *np.isclose(r,r.max(1,keepdims=True)).sum(0))
                a = np.array(values)
                print(tag,15*factor,k,"km",len(a),"scenarios",int(a[:,6].all(1).sum()),"all active")
                r = a.mean(2)
                local = r[:,2]
                cross = r[:,3:5].max(1)
                q = 1 - cross[local>0]/local[local>0]
                print("switch range",len(q),f"{q.min():.4f}",f"{q.max():.4f}","mean gain all vs CM pp", *(round(float(f(100*(r[:,0]-local))),2) for f in (min,max)))
                for name,r in [('equal-home',a.mean(2)),('worst-home',a.min(2))]:
                    print(name, *(f"{100*x:.1f}-{100*y:.1f}"
                          for x,y in zip(r.min(0),r.max(0))))
                    print("CM matches all",int(np.isclose(r[:,0],r[:,2]).sum()),
                          "CM strictly best pair",int((r[:,2]>r[:,3:5].max(1)).sum()))


if __name__ == "__main__":
    report(Path(sys.argv[1]))

"""Co-motion of eye and orbital surface. Aggregate simulations only."""
import sys
from itertools import product
import numpy as np
from transfer import sources, edits, onset, LAYOUT, BUDGET, arrest, EPS


def scenarios(sides, depth, layout):
    for ray, globe in sides:
        x,y,z = ray
        shift = edits(ray,25)[0]
        for u,h,r in product((-8,0,8),range(-12,13,4),(12,16,20)):
            centres = [(u+a,h+b) for a,b in LAYOUT[layout]]
            q = np.maximum.reduce([r*r-(x-a)**2-(z-b)**2 for a,b in centres])
            j = q>=0
            g = y[j]-np.sqrt(q[j])-onset(centres,r,depth,globe)
            # Even at maximum edit, samples farther away cannot engage.
            keep = g<=12+EPS
            yield h,g[keep],shift[j][keep]


def compression(g,area):
    return arrest(g,area,100,BUDGET)[0]


def gains(g,move,area,steps):
    assert np.all((0<=move)&(move<=4+EPS))
    base = compression(g,area)
    out = np.array([base-compression(g-move+s,area) for s in steps])
    assert np.all(np.diff(out,axis=0)<=EPS)
    assert np.all(out[0]>=-EPS) and np.all(out[-1]<=EPS)
    return out


def run(path):
    steps = [0,.25,.5,1,2,3,4]
    print("control = eye alone at 1, patch benefit at shifted eye, uniform shift maximum error")
    print("surface layout D band | total gain for eye shifts", *steps,"| better worse at 1")
    for name,area,sides in sources(path):
        for depth in ([None,0] if name=="atlas" else [0]):
            for layout in ("vertical","across"):
                data = list(scenarios(sides,depth,layout))
                assert len(data)==126
                h = np.array([a for a,_,_ in data])
                result = np.stack([gains(g,m,area,steps) for _,g,m in data])
                base_shift = np.stack([compression(g,area)-compression(g+1,area) for _,g,m in data])
                uniform = max(abs(compression(g,area)-compression((g-1)+1,area)).max()
                              for _,g,m in data)
                assert uniform < EPS
                print("control",name+("native" if depth is None else ""),layout,
                      f"{base_shift[:,1].sum():.4f}",f"{(result[:,3,1]-base_shift[:,1]).sum():.4f}",
                      f"{uniform:.6f}")
                for i,d in enumerate((2,4,8)):
                    for band,mask in [("all",h>=-12),("high",h>=8),("rest",h<8)]:
                        if d!=4 and band!="all":
                            continue
                        x = result[mask,:,i]
                        print(name+("native" if depth is None else ""),layout,d,band,
                              *(f"{v:.4f}" for v in x.sum(0)),
                              np.count_nonzero(x[:,3]>EPS),np.count_nonzero(x[:,3]<-EPS))


if __name__=="__main__":
    run(sys.argv[1])

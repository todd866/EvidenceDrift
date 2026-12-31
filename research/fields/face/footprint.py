"""Extra orbital clearance from a projected upper patch. Rigid contact only."""
from itertools import product
import sys

import numpy as np
from transfer import sources, edits


def margins(ray, move, radius, u, h):
    x,y,z = ray
    q = radius**2-(x-u)**2-(z-h)**2
    keep = q>=0
    if not keep.any():
        return -np.inf,-np.inf
    eye = 12-np.sqrt((radius+12)**2-u*u-h*h)
    gap = eye-y[keep]+np.sqrt(q[keep])
    return gap.max(),(gap+move[keep]).max()


def run(path):
    print("surface patch radius paths pre_first gain0 gain2 gain4 gain8")
    grid = [(x,z) for x,z in product(range(-12,13,2),repeat=2) if x*x+z*z<=144]
    for name,_,sides in sources(path):
        for height in (25,19):
            frames = [(ray,edits(ray,height)[0]) for ray,_ in sides]
            for radius in (2,4,8,12,20,35,60):
                a,b = np.array([margins(ray,move,radius,u,h)
                                for ray,move in frames for u,h in grid]).T
                assert (a<=b).all() and (b<=a+4+1e-8).all()
                print(name,height,radius,len(a),sum(a>1e-8),
                      *(sum((a<=t+1e-8)&(b>t+1e-8)) for t in (0,2,4,8)))


if __name__=="__main__":
    run(sys.argv[1])

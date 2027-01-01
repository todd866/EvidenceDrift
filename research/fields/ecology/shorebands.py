"""Do finite-stock meeting constraints distinguish adjacent coastal strips?"""
from pathlib import Path
import sys
import numpy as np
from shorestock import solve,menu
from shorecarry import choices
from temarafamilies import H,inventory
from temarashore import SITES,grid,levels,paths
from shoreedge import distance,segments
from shorewater import read,coverage,index


def score(d):
    v = solve(menu(choices(d,5),3))
    return np.array([v[j]<=2 for j in (0,1,6,7)]+[v[9]<=2])


def cases(root):
    water = levels(root)
    locs = (np.array([SITES[0],SITES[1],H,SITES[2]]),inventory(root))
    masks = [read(root/name,np.vstack(locs)) for name in ['world20.tif','world.tif']]
    for factor in [1,2]:
        z,s,_ = grid(root,factor)
        step = factor*50
        modern = np.array([coverage(a,step) for a in masks])
        for t in range(95,106):
            h = water[t][0]
            dry = z>h
            for j,loc in enumerate(locs):
                sites = (loc-[34.5,-7.5])*[-1,1]*240/factor-.5
                d,snap = paths(dry,s,sites)
                assert snap<1
                active = (d<=5).sum(axis=0)>=2
                trips = d[:,active]
                axis = (np.argwhere(active)*s) @ ((sites[3]-sites[0])*s)
                r,c = index(active,factor)
                kept = 2*modern[:,r,c]<step**2
                for diag in (0,1):
                    coast = distance(np.argwhere(active)*s,segments(z,h,s,diag))
                    yield (t,factor,j,diag),trips,coast,kept,axis


def windows(d,mask,n,axis):
    # Every consecutive n-cell window along the cave axis. Also
    # retain empty windows when the matching band has no cells.
    idx = np.flatnonzero(mask)
    idx = idx[np.argsort(axis[idx],kind='stable')]
    return np.array([score(d[:,idx[i:i+n]]) for i in range(len(idx)-n+1)])


def compare(block):
    base = block[0]
    for i,other in enumerate(block[1:],1):
        gap = other[:,0]-base[:,0]
        print('vs',i,'cell gap min max',gap.min(),gap.max())
        for j in (1,2,3,6):
            print('column',j,'near only both other only neither',
                  *[int(np.sum((base[:,j]==x)&(other[:,j]==y))) for x,y in [(1,0),(1,1),(0,1),(0,0)]])


def shift(root):
    water = levels(root)
    locs = (np.array([SITES[0],SITES[1],H,SITES[2]]),inventory(root))
    results = []
    for factor in [1,2]:
        z,s,_ = grid(root,factor)
        for t in range(95,106):
            h = water[t][0]
            dry = z>h
            for j,loc in enumerate(locs):
                original = (loc-[34.5,-7.5])*[-1,1]*240/factor-.5
                y,x = (original[3]-original[0])*s
                inland = np.array([x,-y])/np.hypot(y,x)
                for km in (0,2):
                    sites = original+km*inland/s
                    d,snap = paths(dry,s,sites)
                    assert snap<1
                    active = (d<=5).sum(axis=0)>=2
                    for diag in (0,1):
                        coast = distance(np.argwhere(active)*s,segments(z,h,s,diag))
                        vals = []
                        for i in range(9):
                            mask = (coast<=i+1)&((coast>i)|(i==0))
                            vals.append(score(d[:,active][:,mask]))
                        results.append((km,np.asarray(vals,dtype=int)))
    for km in (0,2):
        a = sum(v for k,v in results if k==km)
        print('shift',km,'self, adaptive, adaptive only by band')
        for v in [a[:,0],a[:,2],a[:,2]-a[:,3]]:
            print(*v)


def main(root):
    rows = []
    matched = []
    for key,d,coast,kept,axis in cases(root):
        bands = [coast<=1]+[(coast>i)&(coast<=i+1) for i in range(1,6)]
        for i,k in enumerate(bands):
            tests = [score(d[:,k&v]) for v in [np.ones_like(k),*kept]]
            rows.append((*key,i,k.sum(),*tests[0],tests[0][2] and not tests[0][3],*np.ravel(tests[1:])))
            if i:
                n = min(k.sum(),bands[0].sum())
                for side,mask in enumerate((bands[0],k)):
                    v = windows(d,mask,n,axis).astype(int)
                    v = np.column_stack((v,v[:,2]-v[:,3]))
                    matched.append((i,side,*v.min(0),*v.max(0)))
    a = np.array(rows,dtype=int)
    block = [a[a[:,4]==i] for i in range(6)]
    for i,b in enumerate(block):
        print('band',i,'cells',b[:,5].min(),b[:,5].max(),'scores',*b[:,6:].sum(0))
        print('100',*b[b[:,0]==100,6:].sum(0))
        print('grid split for self, modern self 2020/21, adaptive, modern adaptive 2020/21',
              *[list(map(int,b[b[:,1]==g][:,[6,12,17,8,14,19]].sum(0))) for g in [1,2]])
    compare([b[:,5:] for b in block])
    m = np.array(matched)
    for i in range(1,6):
        for j in range(2):
            print('matched',i,j,'min then max',*m[(m[:,0]==i)&(m[:,1]==j),2:].sum(0))


    shift(root)


if __name__=='__main__':
    main(Path(sys.argv[1]))

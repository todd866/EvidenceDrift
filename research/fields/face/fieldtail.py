"""Empirical magnitude and upper tail comparisons over all matched elements."""
from pathlib import Path
import sys
import numpy as np
from fieldcompare import zones, data


def runs(flag):
    p = np.flatnonzero(np.diff(np.r_[False,flag,False].astype(int)))
    return [(i.item()+1,j.item()) for i,j in p.reshape(-1,2)]


def tails(a,b):
    x,y = (np.sort(v)[::-1] for v in (a,b))
    return np.cumsum(x), np.cumsum(y)


def report(root):
    parts = zones(np.load(root/'cells.npy'))
    for h,taper in [(.1,8),(.2,8),(.1,4),(.1,12)]:
        a,b = data(root,h,taper)
        print('step',h,'taper',taper)
        for i in [0,1]:
            print('TC'[i], 'region min_pct max_pct pct_all first_and_last_rank_runs_with_higher_sum')
            for name,mask in parts.items():
                x,y = tails(a[mask,i],b[mask,i])
                d = 100*(y/x-1)
                r = runs(y>x)
                print(name,f'{d.min():.4f} {d.max():.4f} {d[-1]:.4f}',len(r),r[:3],r[3:][-2:])
            print('k original_mean projected_mean pct_change overlap')
            ix,iy = (np.argsort(-v[:,i]) for v in (a,b))
            for k in (1,10,32,100,1000,10000,50000,len(a)):
                u,v = x[k-1]/k,y[k-1]/k
                print(k,f'{u:.8f} {v:.8f} {100*(v/u-1):.3f}',np.intersect1d(ix[:k],iy[:k]).size)


if __name__ == '__main__':
    report(Path(sys.argv[1]))

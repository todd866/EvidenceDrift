"""Rank comparisons and matched directions of change at the original 32 rear sites."""
from pathlib import Path
import sys
import numpy as np
from fieldcompare import zones, data


def ranks(v):
    return np.sort(np.rint(v*1e8).astype(np.int64))[::-1]


def report(root):
    rear = zones(np.load(root/'cells.npy'))['rear']
    for h,taper in [(.1,8),(.2,8),(.1,4),(.1,12)]:
        a,b = [v[rear,:2] for v in data(root,h,taper)]
        dt,dc = (b-a).T
        print('step',h,'taper',taper,'T down C up both',sum(dt<0),sum(dc>0),sum((dt<0)&(dc>0)))
        print('sum changes T C break-even C/T weight',*(f'{x:.8f}' for x in (dt.sum(),dc.sum(),-dt.sum()/dc.sum())))
        for i in [0,1]:
            x,y = ranks(a[:,i]),ranks(b[:,i])
            print('TC'[i], 'original',*x)
            print('TC'[i], 'projected',*y)
            print('ranks higher',sum(y>x),'lower',sum(y<x))
            # Smallest margin after allowing one last place per cell on both sides.
            diff = (1-2*i)*(x-y)
            print('min prefix margin',np.cumsum(diff-2).min())


if __name__ == '__main__':
    report(Path(sys.argv[1]))

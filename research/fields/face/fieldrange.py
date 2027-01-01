"""Find consecutive ranks with the same trade-off across sensitivity runs."""
from pathlib import Path
import sys
import numpy as np
from fieldcontact import rings
from fieldcompare import data
from fieldtail import runs


def bounds(root):
    d = rings(np.load(root/'cells.npy'))
    for h,taper in [(.1,8),(.2,8),(.1,4),(.1,12)]:
        a,b = data(root,h,taper)
        for k in range(5):
            x,y = [np.sort(v[d>=k,:2],axis=0)[::-1].cumsum(axis=0) for v in (a,b)]
            yield h,taper,k,100*(y/x-1)


def report(root):
    n = 191015
    lower = np.full((n,2),np.inf)
    upper = np.full((n,2),-np.inf)
    for h,taper,k,diff in bounds(root):
        lower = np.minimum(lower,diff[:n])
        upper = np.maximum(upper,diff[:n])
    print('k where top tensile mean falls and top compressive mean rises')
    print('all four settings, each with five nested masks')
    print(runs((upper[:,0]<0)&(lower[:,1]>0)))
    for k,j in [(100,3000),(500,1500),(1000,1000),(100000,n)]:
        print(k,j,'min T C and max T C (%)',
              *(f'{x:.5f}' for x in [*lower[k-1:j].min(0),*upper[k-1:j].max(0)]))


if __name__ == '__main__':
    report(Path(sys.argv[1]))

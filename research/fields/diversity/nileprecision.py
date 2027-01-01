"""Monte Carlo standard errors from independent synthetic windows."""
from pathlib import Path
import sys
import numpy as np
from nileflow import data,sample,freq


def contrasts(d,north,r=0,other=0):
    code,ext,w=d
    i,j=(0,50) if north else (50,0)
    a=freq(np.c_[code[:,i:i+40-r],code[:,200:200+r]])>0
    b=freq(np.c_[code[:,j:j+40-other],code[:,240-other:240]])>0
    est=[]
    for threshold in (0,20):
        gap=np.zeros(len(a))
        value=0.
        for sign,m in [(1,a&~b&~w),(-1,b&~a&~w)]:
            x=(m&(ext>threshold)).sum(axis=1)
            y=m.sum(axis=1)
            p=x.sum()/y.sum()
            gap+=sign*(x-p*y)/y.mean()
            value+=sign*p
        est.extend([value*100,gap.std(ddof=1)*100/np.sqrt(len(a))])
    v=sample(d,north,r,4,other=other)
    np.testing.assert_allclose(est[::2],v[[5,7]]-v[[6,8]])
    return np.array(est)


def main(root):
    print('Egypt minus Ethiopia pp, MC SE for presence and for high frequency')
    for j in range(2):
        for pulse in [None,'other','source']:
            d=data(root,pulse,j)
            for north in [False,True]:
                print(j,pulse,'N' if north else 'S',contrasts(d,north).round(2))
            if pulse is None:
                for r,other in [(2,0),(8,0),(8,4)]:
                    print(j,'S late',r,other,contrasts(d,False,r,other).round(2))


if __name__=='__main__':
    main(Path(sys.argv[1]))

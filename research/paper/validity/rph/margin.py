"""Aggregate disagreement at fixed tolerances, in millionths of probability."""
import numpy as np
from crossfit import datasets, forecasts


def audit(d,t):
    d=np.asarray(d)
    if (d.ndim!=2 or not d.size or d.dtype.kind!='i' or t<=0 or t>1000000
        or np.any(d>1000000) or np.any(d< -1000000)):
        raise ValueError("expected signed contrast matrix and positive tolerance")
    s=np.sort(d.astype(np.int64),axis=0)
    depth=np.minimum((s>=t).sum(axis=0),(s<=-t).sum(axis=0))
    # Candidate window starts at a smallest retained estimate.
    keep=np.maximum.reduce([((s>=lo)&(s<=lo+2*t)).sum(axis=0) for lo in s])
    outside=len(s)-keep
    return (int(sum(depth>=1)),int(sum(depth>=5)),int(sum(outside>0)),
            int(outside.sum()),d.size)


def report(data):
    fits=np.array([forecasts(*data,i) for i in range(2000,2020)])
    diff=np.rint((fits[:,:,:,1]-fits[:,:,:,0])*1000000).astype(np.int64)
    for j,key in enumerate(('means','add','interaction')):
        print(key,[audit(diff[:,j],p*10000) for p in (1,2,5,10)])


if __name__=='__main__':
    for name,data in datasets():
        print(name)
        report(data)

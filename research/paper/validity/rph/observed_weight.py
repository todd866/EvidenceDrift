"""Exploratory delete-one sensitivity with full nested refits."""
from pathlib import Path
import sys
import numpy as np
from scipy.special import expit
from observed import read,fit,metrics


def differences(data):
    full=data.sum(axis=0)
    k=len(full)//2
    X=np.column_stack([np.repeat(np.eye(k),2,axis=0),np.tile([1,0],k)])
    diffs=[]
    for tr,te in zip(full-data,data):
        if np.any(tr==0):
            raise ValueError('pure training cell')
        n=tr.sum(axis=1)
        y=tr[:,1]
        additive=expit(X@fit(X,n,y))
        diffs.append(metrics(te,y/n)[0]-metrics(te,additive)[0])
    return np.array(diffs)


def weights(diffs,sizes):
    return np.array([diffs.sum()/sizes.sum(),np.mean(diffs/sizes)])


def sensitivity(data):
    sizes=data.sum(axis=(1,2))
    diffs=differences(data)
    delta=weights(diffs,sizes)
    print('separate minus additive, person and district',delta.round(9).tolist())
    if delta[0]*delta[1]<0:
        print('break-even district share',round(delta[0]/(delta[0]-delta[1]),6))
    results=[]
    for i in range(len(data)):
        subset=data[np.arange(len(data))!=i]
        results.append(weights(differences(subset),subset.sum(axis=(1,2))))
    arr=np.array(results)
    print('delete-one min',arr.min(axis=0).round(9).tolist())
    print('delete-one max',arr.max(axis=0).round(9).tolist())
    print('separate wins',np.sum(arr<0,axis=0).tolist())
    print('additive wins',np.sum(arr>0,axis=0).tolist())


if __name__=='__main__':
    sensitivity(read(Path(sys.argv[1])))

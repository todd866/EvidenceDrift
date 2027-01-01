"""Summarise projection contrasts separately for each reconstruction."""
import sys
import numpy as np


def read(path):
    return {(c,a,w,t,h,n,u):v for c,a,w,t,h,_,n,u,*v in
            np.loadtxt(path,skiprows=2)}


def summarize(rows):
    for c,n in [(640,25),(512,25),(384,25),(640,32),(512,32),(384,32),(0,32)]:
        keys = [k for k in rows if k[0]==c and k[1]==0 and k[4]==.05 and k[5]==n]
        a = np.array([rows[k] for k in keys])
        b = np.array([rows[(c,3,*k[2:])] for k in keys])
        if not len(keys):
            continue
        d = np.sign(b-a)
        print('cut, targets, pairs',c,n,len(keys))
        print('lower, tied, higher by total, surface, volume')
        for s in (-1,0,1):
            print(*(d==s).sum(axis=0))
        print('opposite directions total vs volume',sum(d[:,0]*d[:,2]<0))
        print('volume larger than surface, below total',
              sum(a[:,1]<a[:,2])+sum(b[:,1]<b[:,2]),
              sum(a[:,2]<a[:,0])+sum(b[:,2]<b[:,0]))
        print('straight unsmoothed cutoff, original then projected')
        for i,k in enumerate(keys):
            if k[2]==k[3]==0:
                print(k[-1],*a[i].astype(int),*b[i].astype(int))
    fine = [(np.array(rows[c,a,w,t,.05,n,u]),np.array(v))
            for (c,a,w,t,h,n,u),v in rows.items() if h==.1]
    diff = np.abs(np.subtract(*zip(*fine)))
    print('step pairs, counts changed by measure, largest absolute change')
    print(len(fine),*(diff>0).sum(axis=0),int(diff.max()))


if __name__ == '__main__':
    summarize(read(sys.argv[1]))

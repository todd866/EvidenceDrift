"""Reapply the three-pad comparison to Kirchner's open Halle skull segmentation."""
from hashlib import sha256
from itertools import product
from pathlib import Path
import gzip
import sys
from scipy.ndimage import label
import numpy as np
from browrear import crop, response, contacts, fields

SHA = '7cbb67ff56c2682515f3dd681044a36231be8526b9101332f9b720dec9c185e8'


def spans_width(a):
    labels,_ = label(a>0)
    return bool(np.intersect1d(labels[:,:,0],labels[:,:,-1]).any())


def block(a):
    assert a.shape==(16,1700,1150)
    return (a[:,:1696,:1144]>0).reshape(16,212,8,143,8).sum((0,2,4),dtype=np.int16)


def reduce_scan(path):
    if sha256(Path(path).read_bytes()).hexdigest()!=SHA:
        raise ValueError('unexpected NRRD')
    out = []
    spans = []
    with open(path,'rb') as f:
        while f.readline()!=b'\n':
            pass
        with gzip.GzipFile(fileobj=f) as z:
            for k in range(87):
                a=np.frombuffer(z.read(16*1700*1150*2),'<i2').reshape(16,1700,1150)
                if 48<=k<=57:
                    spans.append(spans_width(a[:,1360:1696,272:888]))
                out.append(block(a))
    print("full resolution spanning slabs 48 to 57",*map(int,spans))
    return np.stack(out).transpose(2,1,0)


def adapt(counts,level,cut):
    # Larger source row indices face the nose. Reverse slice order too.
    raw=np.zeros((157,230,30),np.int16)
    raw[8:151,15:227,:]=(counts[:,::-1,level+13:level-17:-1]>=cut)*2000
    return raw


def report(counts):
    print('level threshold held pad gap | travel rear unchangedRear rearGauss rearP90 frozenRear | rear change centre mix unchangedMix (%)')
    for level,cut in [(52,512),(52,384),(52,640),(54,512)]:
        raw = adapt(counts,level,cut)
        ref = response(raw,0,False)[2]
        cells = crop(raw,8)
        x,y,z = cells.T
        assert min(y)>0 and max(y)<211 and min(x)==-8 and max(x)==84
        for held in [False,True]:
            q,t = contacts(raw,8,held,ref)
            v,sizes = fields(raw,8,held,ref,q)
            print('elements, paired, unchanged',len(cells),sizes[1],sizes[2])
            delta = 100*(v[2]-v[1])/v[0]
            travel = 100*(t[:,2]-t[:,1])/t[:,0]
            changes = 100*(v[1:,:len(q)]/v[0,:len(q)]-1)
            for i,(pad,gap) in enumerate(product([0,5,50],[0,1,4,16])):
                values = [travel[i],*delta[i,[3,6,4,5]],delta[i+len(q),3],
                          *changes[:,i,3],changes[1,i,6]]
                print(level,cut,int(held),pad,gap,*(f'{x:.5f}' for x in values),flush=True)


if __name__ == '__main__':
    report(reduce_scan(sys.argv[1]))

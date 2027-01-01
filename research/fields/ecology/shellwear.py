"""Reanalyse Qafzeh experimental reference tables S3-S7."""
from pathlib import Path
from zipfile import ZipFile
from xml.etree import ElementTree as ET
from hashlib import sha256
from itertools import combinations
import numpy as np
import sys


def load(root):
    path=root/'s.docx'
    assert sha256(path.read_bytes()).hexdigest()=='3d410a3f3d035464be20ff29b1c10c042ff1bf5d09b09d79f7319236f319e33c'
    with ZipFile(path) as z:
        doc=ET.fromstring(z.read('word/document.xml'))
    tables=[[[ ''.join(c.itertext()).strip() for c in r.findall('{*}tc')]
             for r in t.findall('{*}tr')][1:] for t in doc.findall('.//{*}tbl')]
    ids=[r[0] for r in tables[2]]
    assert len(set(ids))==len(ids)==13
    labels=[]
    for _,h,_ in tables[2]:
        if h:
            current=h.split()[0]
        labels.append(current)
    assert labels==['Soft']*5+['Medium']*4+['Hard']*4
    blocks=[]
    for t in tables[3:]:
        assert [r[0] for r in t]==ids
        blocks.append(np.array([r[2:] for r in t]))
    assert [b.shape[1] for b in blocks]==[2,6,4,7]
    return ids,blocks


def assignments():
    out=np.full((90090,13),2,dtype=np.int8)
    i=0
    for soft in combinations(range(13),5):
        for medium in combinations(sorted(set(range(13))-set(soft)),4):
            out[i,list(soft)]=0
            out[i,list(medium)]=1
            i+=1
    assert i==len(out)
    return out


def neighbours(d,mask):
    v=np.where(mask,np.inf,d)
    assert np.isfinite(v.min(1)).all()
    return v==v.min(1)[:,None]


def score(nn,y):
    # Uniform tie splitting, integer weights to keep equality exact.
    scale=np.lcm.reduce(nn.sum(1))
    w=scale//nn.sum(1)
    hits=np.zeros(len(y),dtype=int)
    for i,j in zip(*np.where(nn)):
        hits+=w[i]*(y[:,i]==y[:,j])
    return hits/scale


def report(nn,y):
    s=score(nn,y)
    return s[0],np.mean(s>=s[0])


def main(root,out):
    ids,blocks=load(root)
    y=assignments()
    dist=[(x[:,None,:]!=x[None,:,:]).sum(2) for x in blocks]
    variants=dict(zip(['surface','lines','pits','polish'],dist))
    variants['all']=sum(dist)
    variants['equal blocks']=sum(d*(84//x.shape[1]) for d,x in zip(dist,blocks))
    variants['one absence']=sum(dist)-5*(np.not_equal.outer(blocks[1][:,0]=='None',blocks[1][:,0]=='None'))
    variants['no lines']=sum(dist)-dist[1]
    variants['no polish']=sum(dist)-dist[3]
    mask=np.eye(13,dtype=bool)
    family=mask.copy()
    for group in [('545','577','614','219'),('221','222'),('239','240')]:
        k=[ids.index(a) for a in group]
        family[np.ix_(k,k)]=True
    flax=ids.index('220')
    print('block | expected correct of 13, fraction of label permutations >= observed | related materials withheld, same outputs | nearest to flax')
    scores=[]
    for key,d in variants.items():
        nn=neighbours(d,mask)
        scores.extend(score(neighbours(d,m),y) for m in (mask,family))
        print(key,*np.round([*report(nn,y),*report(neighbours(d,family),y)],6),
              ','.join(np.array(ids)[nn[flax]]))
    peak=np.max(scores,axis=0)
    print("best of 18, count at least as high, total",peak[0],sum(peak>=peak[0]),len(peak))
    print('flax vs sand on limestone matches per block',*[x.shape[1]-d[flax,ids.index('614')] for x,d in zip(blocks,dist)])
    print('flax single-column values unique among 13, by block',
          *[sum((x==x[flax]).sum(0)==1) for x in blocks])
    print('all columns: observed by hardness, related withheld')
    for m in [mask,family]:
        nn=neighbours(sum(dist),m)
        print(*[round(float(np.sum((nn*(y[0]==k)).sum(1)[y[0]==k]/nn.sum(1)[y[0]==k])),5) for k in range(3)])
    plot(dist,ids,out)


def plot(dist,ids,out):
    import matplotlib.pyplot as plt
    names={'545':'Dry sand','577':'Wet sand','221':'Oiled hide','222':'Hide','217':'Papyrus',
           '223':'Wood','239':'Damper clay','240':'Drier clay','614':'Sand on limestone',
           '219':'Limestone','218':'Basalt','246':'Flint'}
    rows=[ids.index(k) for k in names]
    x=np.array([d[ids.index('220'),rows] for d in dist]).T
    n=np.array([2,6,4,7])
    order=np.argsort(x.sum(1),kind='stable')
    a=(n-x)[order]
    fig,ax=plt.subplots(figsize=(7.8,5.1))
    ax.imshow(a/n,cmap='BuGn',vmin=0,vmax=1,aspect='auto')
    ax.set(yticks=range(12),yticklabels=np.array(list(names.values()))[order],
           xticks=range(4),xticklabels=['Surface','Lines','Pits','Polish'])
    ax.xaxis.tick_top()
    for i,j in np.ndindex(a.shape):
        ax.text(j,i,f'{a[i,j]} / {n[j]}',va='center',ha='center',color='white' if a[i,j]/n[j]>.63 else '#163b3e')
    ax.set_title('Attributes shared with the flax experiment',pad=16,loc='left')
    fig.tight_layout()
    fig.savefig(out,dpi=160)


if __name__=='__main__':
    main(Path(sys.argv[1]),sys.argv[2])

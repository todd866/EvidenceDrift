"""Repeatability of the archived ratio column under alternative profile choices."""
from collections import Counter, defaultdict
from hashlib import sha256
from io import BytesIO
from itertools import combinations
from pathlib import Path
import re
import sys
import tarfile
import matplotlib.pyplot as plt
import numpy as np


def read(path):
    groups=defaultdict(list)
    files=rows=0
    seen={}
    with tarfile.open(path) as source:
        for m in source:
            if not m.name.endswith('.csv'):
                continue
            folder,name=m.name.split('/',1)[1].rsplit('/',1)
            raw=source.extractfile(m).read()
            files+=1
            key=sha256(raw).digest()
            if key in seen:
                assert seen[key]==folder
                continue
            seen[key]=folder
            a=np.loadtxt(BytesIO(raw),delimiter=',')
            rows+=len(a)
            assert a.shape[1]==6 and np.isfinite(a).all()
            assert np.allclose(a[:,5],a[:,4]/a[:,3],rtol=1e-8,atol=1e-10)
            if '_30_' in name and re.search(r'linescan\d*_analyzed_data\.csv$',name):
                step=np.median(np.linalg.norm(np.diff(a[:,:2],axis=0),axis=1))
                if .025<=step<=.035:
                    groups[folder].append((name,a[:,5]))
    print('csv, unique, rows after deduplication, folders',files,len(seen),rows,len(set(seen.values())))
    print('eligible files, shells by file count',sum(map(len,groups.values())),sorted(Counter(map(len,groups.values())).items()))
    return {f:[x[1] for x in sorted(v)] for f,v in sorted(groups.items())}


def profile(x,width):
    # Rank within each scan using average ranks for ties.
    q=np.sort(x)
    ranks=(np.searchsorted(q,x)+np.searchsorted(q,x,'right'))/(2*len(x))
    return np.array([np.median(part) for part in np.array_split(ranks,20)]+
                    [np.median(ranks[:width]),np.median(ranks[-width:])])


def distance(a,b):
    x,y=a[:20],b[:20]
    direct=np.abs(x-y).mean(axis=-1)
    reverse=np.abs(x-y[::-1]).mean(axis=-1)
    ends=abs(a[-2:]-b[-2:])
    flip=abs(a[-2:]-b[-2:][::-1])
    return np.array([direct,min(direct,reverse),*ends,min(ends.mean(),flip.mean()),
                     float(np.min([ends.max(),flip.max()])>=.25)])


def compare(scans,width):
    profiles={f:[profile(x,width) for x in v] for f,v in scans.items()}
    paired={f:np.mean([distance(x,y) for x,y in combinations(v,2)],axis=0)
            for f,v in profiles.items() if len(v)>1}
    other={}
    near={}
    for f in paired:
        peers=[g for g in scans if g!=f and g.rsplit('/',1)[0]==f.rsplit('/',1)[0]]
        if not peers:
            continue
        def compare_peer(g):
            return np.mean([distance(x,y) for x in profiles[f] for y in profiles[g]],axis=0)
        other[f]=np.mean([compare_peer(g) for g in peers],axis=0)
        length=lambda g: np.mean(list(map(len,scans[g])))
        near[f]=compare_peer(min(peers,key=lambda g:abs(length(g)-length(f))))
    return list(other),*[np.stack([d[f] for f in other]) for d in (paired,other,near)]


def shuffle_check(scans,reps=99999):
    groups=defaultdict(list)
    for f,v in scans.items():
        if len(v)>1:
            groups[f.rsplit('/',1)[0]].append([profile(x,10) for x in v[:2]])
    rng=np.random.default_rng(108)
    observed=np.zeros(2)
    draws=np.zeros((reps,2))
    total=0
    for v in groups.values():
        n=len(v)
        if n<2:
            continue
        total+=n
        costs=np.array([[distance(a[0],b[1])[[1,4]] for b in v] for a in v])
        idx=np.arange(n)
        observed+=costs[idx,idx].sum(0)
        perm=rng.permuted(np.tile(idx,(reps,1)),axis=1)
        draws+=costs[idx,perm].sum(1)
    return total,observed/total,draws.mean(0)/total,(draws<=observed+1e-12).sum(0)


def main(root,chart):
    scans=read(root/'haua.tar.gz')
    print('mean absolute rank gaps: direct, allow reversal, first, last, unordered ends, unavoidable >=.25 share')
    for w in [1,5,10,20]:
        keys,same,other,near=compare(scans,w)
        for label,m in [('same',same),('unit',other),('nearest-length',near)]:
            print(w,label,len(m),*np.round(m.mean(0),5))
    keys,same,other,near=compare(scans,10)
    print('units',sorted(Counter(k.rsplit('/',1)[0] for k in keys).items()))
    print('shells closer than unit mean',*(same<other).sum(0))
    unit=[k.rsplit('/',1)[0] for k in keys]
    loo=np.stack([(other-same)[np.array(unit)!=u].mean(0) for u in sorted(set(unit))])
    print('omit one unit min and max gap',np.round(loo.min(0),5),np.round(loo.max(0),5))
    print('all pairs within each folder agree to <.25 after end matching',sum(same[:,5]==0))
    print('all pairs within each folder fail .25 after end matching',sum(same[:,5]==1))
    j=np.argmax(same[:,4])
    print('largest mean end gap',keys[j])
    for x in scans[keys[j]]:
        print(len(x),'end ranks',np.round(profile(x,10)[-2:],5),'end medians',np.round([np.median(x[:10]),np.median(x[-10:])],5))
    n,obs,means,small=shuffle_check(scans)
    print('paired shells for reassignment, observed, shuffled means, counts <= observed of 99999',
          n,np.round(obs,5),np.round(means,5),small)
    fig,axes=plt.subplots(1,2,figsize=(10,4.6),layout='constrained')
    for ax,col,title in zip(axes,[1,4],['Whole profile, either direction','Two ends, either order']):
        lim=max(same[:,col].max(),other[:,col].max())+.025
        ax.plot([0,lim],[0,lim],color='gray',ls='--')
        ax.scatter(other[:,col],same[:,col],color='#056d69',alpha=.8)
        ax.set(xlabel='Different shells in same unit',ylabel='Same shell',title=title,
               xlim=(0,lim),ylim=(0,lim),aspect='equal')
    fig.suptitle('Mean absolute difference in within-scan rank')
    fig.savefig(chart,dpi=145)


if __name__=='__main__':
    main(Path(sys.argv[1]),sys.argv[2])

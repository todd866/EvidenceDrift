"""Frozen transfer protocol sensitivity. Units are trial-arm positions."""
from collections import defaultdict
from itertools import combinations
from birth import NAMES, trials
from design import certificate

# (review label, nominal progesterone or DYD mg per day, days per IM dose)
# Trial 22 uses the continuation dose. Trial 33 combination shown explicitly.
DOSE={
    22: [('IM',60,1),('IM+hCG',60,1)],
    33: [('IM',50,1),('IM+VS',(50,400),3),('VS',400,0)],
    36: [('IM',100,1),('DYD',40,0),('VG',180,0)],
    37: [('IM',100,1),('DYD',40,0),('VS',800,0)],
    44: [('IM',40,1),('VG',90,0)],
}
MODES=('label','background','dose','both','study')


def frame():
    if {i:[NAMES[j] for j,_,_ in a] for i,a in trials(188).items()} != {
            i:[r[0] for r in a] for i,a in DOSE.items()}:
        raise ValueError('review crosswalk')
    return {(i,r[0]):r[1:] for i,a in DOSE.items() for r in a}


def coding(arms,mode):
    if mode not in MODES:
        raise ValueError(mode)
    return {(i,l):(l, i in (22,44) if mode in ('background','both') else None,
                   d if mode in ('dose','both') else None,
                   i if mode=='study' else None)
            for (i,l),d in arms.items()}


def components(nodes,edges):
    groups={x:x for x in nodes}
    for x,y in edges:
        a,b=groups[x],groups[y]
        if a!=b:
            groups={k:a if v==b else v for k,v in groups.items()}
    return groups


def audit(mode):
    arms=frame()
    node=coding(arms,mode)
    nodes=list(dict.fromkeys(node.values()))
    targets=[(a,b) for a,b in combinations(arms,2) if a[1]!=b[1]]
    direct=[(a,b) for a,b in targets if a[0]==b[0]]
    def edges(omit=None):
        return [(node[a],node[b]) for a,b in direct if a[0]!=omit]
    def answer(g):
        return {(a,b) for a,b in targets if g[node[a]]==g[node[b]]}
    g=components(nodes,edges())
    found=answer(g)
    by_label=defaultdict(list)
    def diff(x,y):
        return tuple(int(k==x)-int(k==y) for k in nodes)
    A=[diff(x,y) for x,y in edges()]
    for a,b in targets:
        yes=(a,b) in found
        by_label[tuple(sorted((a[1],b[1])))].append(yes)
        rank,kind,_=certificate(A,diff(node[a],node[b]))
        if (kind=='recover')!=yes or rank!=len(nodes)-len(set(g.values())):
            raise ValueError('certificate disagreement')
    robust=found.copy()
    loss={}
    for i in DOSE:
        kept=answer(components(nodes,edges(i)))
        robust &= kept
        loss[i]=len(found-kept)
    gains=defaultdict(list)
    for x,y in combinations(dict.fromkeys(g.values()),2):
        gains[len(answer(components(nodes,edges()+[(x,y)]))-found)].append(
            tuple(sorted({a[0] for a,v in node.items() if g[v] in (x,y)})))
    return dict(nodes=len(nodes),groups=len(set(g.values())),total=len(targets),
                direct=len(direct),direct_labels=len({tuple(sorted((a[1],b[1]))) for a,b in direct}),
                supported=len(found),robust=len(robust),loss=loss,
                any_pair=sum(map(any,by_label.values())),all_pairs=sum(map(all,by_label.values())),
                best=max(gains,default=0),joins=gains.get(max(gains,default=0),[]),
                cells={k:(sum(v),len(v)) for k,v in by_label.items()})


if __name__=='__main__':
    for mode in MODES:
        r=audit(mode)
        cells=r.pop('cells')
        print(mode,r)
        if mode=='both':
            print(cells)

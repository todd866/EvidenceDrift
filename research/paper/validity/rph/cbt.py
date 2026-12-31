"""Support for component toggles. Read only design fields, emit aggregate counts."""
import csv
from collections import defaultdict
from fractions import Fraction as F
from hashlib import sha256
from itertools import combinations
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory
from urllib.request import urlopen
from design import certificate

URL='https://raw.githubusercontent.com/cran/metadat/master/data/dat.lopez2019.rda'
HASH='a3f4ec6848b41ef4634ef7992151ddfae6044a8b777a61b1f635f2ebaff7808c'
CBT=('F2F CBT','Multimedia CBT','Hybrid CBT')
MODES=CBT+('No treatment','Placebo','Wait list')
BITS='cog ba psed home prob soc relax goal final mind act'.split()


def load():
    with urlopen(URL,timeout=35) as r:
        raw=r.read()
    if sha256(raw).hexdigest()!=HASH:
        raise ValueError('source changed')
    with TemporaryDirectory() as tmp:
        path=Path(tmp)/'input.rda'
        path.write_bytes(raw)
        code="""load(commandArgs(TRUE)[1]);d=dat.lopez2019
        d$study=match(d$study,unique(d$study))
        write.csv(d[,c(1,2,7,8,13:23)],row.names=FALSE)"""
        out=subprocess.check_output(['Rscript','--vanilla','-e',code,str(path)],text=True)
    trials=defaultdict(list)
    for row in csv.DictReader(out.splitlines()):
        mode=row['treatment']
        bits=tuple(int(row[k]) for k in BITS)
        if (mode not in MODES+('TAU',) or set(bits)-{0,1}
            or (mode not in CBT and any(bits))):
            raise ValueError('coding')
        trials[row['study']].append((mode,bits,int(row['group']),int(row['tailored'])))
    if len(trials)!=76 or sum(map(len,trials.values()))!=172:
        raise ValueError('frame')
    return list(trials.values())


def features(arm,model):
    mode,b,_,_=arm
    v=tuple(int(mode==m) for m in MODES)
    if model=='specific':
        v+=tuple(int(mode==m)*bit for m in CBT for bit in b)
    else:
        v+=b
    if model!='main':
        v+=tuple(x*y for x,y in combinations(b,2))
    return v


def minus(x,y):
    return tuple(a-b for a,b in zip(x,y,strict=True))


def reduce_row(v,basis):
    v=list(map(F,v))
    for j,row in basis.items():
        if v[j]:
            k=v[j]
            v=[a-k*b for a,b in zip(v,row,strict=True)]
    return v


def basis_for(A):
    basis={}
    for row in A:
        v=reduce_row(row,basis)
        if any(v):
            j=next(k for k,x in enumerate(v) if x)
            basis[j]=[x/v[j] for x in v]
    return basis


def queries(trials):
    for study in trials:
        for a in study:
            m,b,g,t=a
            if m in CBT:
                for i,k in enumerate(BITS):
                    yield k,a,(m,b[:i]+(1-b[i],)+b[i+1:],g,t)


def linear(trials,model):
    f=lambda a:features(a,model)
    A=[minus(f(a),f(study[0])) for study in trials for a in study[1:]]
    basis=basis_for(A)
    seen=set()
    answers=[]
    for k,a,b in queries(trials):
        target=minus(f(b),f(a))
        ok=not any(reduce_row(target,basis))
        if ok not in seen:
            rank,kind,_=certificate(A,target)
            if rank!=len(basis) or (kind=='recover')!=ok:
                raise ValueError('certificate disagrees')
            seen.add(ok)
        answers.append(ok)
    return len(basis),len(A[0]),answers


def network(trials,size=2,questions=None):
    adj=defaultdict(set)
    for study in trials:
        nodes={a[:size] for a in study}
        for x in nodes:
            adj[x].update(nodes-{x})
    groups={}
    count=0
    for x in adj:
        if x in groups:
            continue
        count+=1
        stack=[x]
        while stack:
            y=stack.pop()
            if y not in groups:
                groups[y]=count
                stack.extend(adj[y])
    edges=[(a[:size],b[:size]) for k,a,b in (queries(trials) if questions is None else questions)]
    return (len(groups),count,[x in groups and groups[x]==groups.get(y) for x,y in edges],
            [y in adj.get(x,()) for x,y in edges])


def stability(trials,size=2):
    q=list(queries(trials))
    pairs=[]
    for i,study in enumerate(trials):
        for a,b in combinations(study,2):
            if (a[0] in CBT and a[0]==b[0] and a[2:size]==b[2:size]
                and sum(x!=y for x,y in zip(a[1],b[1],strict=True))==1):
                pairs.append((i,frozenset((a[:size],b[:size]))))
    full=network(trials,size,q)[2]
    robust=full.copy()
    losses=[]
    for i in range(len(trials)):
        kept=network(trials[:i]+trials[i+1:],size,q)[2]
        if any(k and not f for k,f in zip(kept,full,strict=True)):
            raise ValueError('support increased')
        robust=[a and b for a,b in zip(robust,kept,strict=True)]
        losses.append(sum(full)-sum(kept))
    return (len({i for i,e in pairs}),len(pairs),len({e for i,e in pairs}),
            sum(robust),sum(v for v,(k,a,b) in zip(robust,q) if k=='ba'),
            sum(l>0 for l in losses),max(losses,default=0))


def report(trials):
    for size in (2,4):
        print('stability',size,stability(trials,size))
    q=list(queries(trials))
    for model in ('main','pair','specific','package','direct','detailed','exact'):
        size=4 if model in ('detailed','exact') else 2
        if model in ('main','pair','specific'):
            r,n,answers=linear(trials,model)
        else:
            n,c,connected,direct=network(trials,size)
            r=n-c
            answers=direct if model in ('direct','exact') else connected
        distinct={}
        for (k,a,b),ok in zip(q,answers,strict=True):
            key=(k,a[:size])
            if distinct.setdefault(key,ok)!=ok:
                raise ValueError('inconsistent')
        print(model,r,n,sum(answers),len(q),sum(distinct.values()),len(distinct),
              [sum(v for (k,a,b),v in zip(q,answers) if k==bit) for bit in BITS])


if __name__=='__main__':
    report(load())

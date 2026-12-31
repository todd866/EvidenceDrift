"""Finite holdout-completion bounds. No individual outputs."""
import csv
from hashlib import sha256
from urllib.request import urlopen
import numpy as np
from rule_value import halves, logistic, choice, gain

SOURCES={
    "colon":("6f3472a64f696e3195daa198f054180c3e4c66408f7fb8c548c6f4c7b8f898ee",1095),
    "veteran":("3fba5cb9b15a10ab94d54e28b54d2c39d95c27b0fcff1c57aee0eb7edfd93950",90),
    "pbc":("797ea9b6abfec34297ef07f361a2e0bfdd90c3c2def180adf8547ea30e75b613",1095),
    "gbsg":("9fa0fef0575d04d3273869be28405307f1b02993751498e8a0c844541cccd5d9",730),
    "udca1":("d67d72eaefe15a05038e0550b91ff361dc32fb3eab0ba17738517a95f6fec686",730),
}


def horizon(time,event,day):
    if time>day:
        return 1
    if event:
        return 0
    return 1 if time==day else -1


def load(name):
    digest,day=SOURCES[name]
    url="https://vincentarelbundock.github.io/Rdatasets/csv/survival/"+name+".csv"
    with urlopen(url,timeout=25) as response:
        raw=response.read()
    if sha256(raw).hexdigest()!=digest:
        raise ValueError("recheck "+name)
    out=[]
    for r in csv.DictReader(raw.decode().splitlines()):
        time="time"
        if name=="colon":
            if r["etype"]!="2" or r["rx"]=="Lev":
                continue
            a=("Obs","Lev+5FU").index(r["rx"])
            x=[r[k] for k in ("age","sex","obstruct","extent","node4")]
        elif name=="veteran":
            a=("1","2").index(r["trt"])
            x=[r[k] for k in ("age","karno","prior","diagtime")]
            x.extend(int(r["celltype"]==v) for v in ("smallcell","adeno","large","squamous"))
        elif name=="pbc":
            if not r["trt"]:
                continue
            a=("2","1").index(r["trt"])
            x=[r["age"],int(r["sex"]=="m"),r["bili"],r["albumin"],r["edema"]]
        elif name=="gbsg":
            a=int(r["hormon"])
            time="rfstime"
            x=[r[k] for k in ("age","size","grade","nodes","pgr")]
        else:
            time="futime"
            a=int(r["trt"])
            x=[r["stage"],r["bili"]]
        y=horizon(float(r[time]),int(r["status"])!=0,day)
        out.append((a,y,*x))
    d=np.asarray(out,dtype=float)
    if not np.isfinite(d).all():
        raise ValueError("nonfinite features")
    if name=="veteran" and not (d[:,-4:].sum(1)==1).all():
        raise ValueError("cell mapping")
    return d[:,0].astype(int),d[:,1],d[:,2:]


def bounds(y,score):
    lo=score(np.where(y<0,0,y))
    hi=score(np.where(y<0,1,y))
    return np.minimum(lo,hi).mean(),np.maximum(lo,hi).mean()


def run(data,seed):
    a,y,x=data
    train=halves(a,seed)
    use=train & (y>=0)
    A,Y=a[~train],y[~train]
    ref=np.tile([y[use & (a==i)].mean() for i in (0,1)],(len(A),1))
    models=[logistic(x[use],a[use],y[use],x[~train],i) for i in (False,True)]
    def err(p,v):
        return (p[np.arange(len(A)),A]-v)**2
    for p in models:
        delta=choice(p)-choice(ref)
        yield (abs(delta).mean(),*bounds(Y,lambda v:err(p,v)-err(ref,v)),
               *bounds(Y,lambda v:gain(A,v,delta,models[0])),
               *bounds(Y,lambda v:gain(A,v,delta,ref)))



def stability(r):
    return (sum(r[:,3]>0),sum(r[:,0]==0),sum(r[:,4]<0),
            sum((r[:,0]>0)&(r[:,3]<=0)&(r[:,4]>=0)))


def mayo(data):
    from itertools import product
    from rule_value import summary
    a,y,x=data
    train=halves(a,1620)
    use=train & (y>=0)
    A,Y=a[~train],y[~train]
    ref=np.tile([y[use & (a==i)].mean() for i in (0,1)],(len(A),1))
    mu,p=[logistic(x[use],a[use],y[use],x[~train],i) for i in (False,True)]
    delta=choice(p)-choice(ref)
    print("training rates",ref[0],"active",choice(p).sum(),"changed",sum(delta!=0))
    for assign in (0,1):
        d=(delta!=0)&(A==assign)
        print("changed",assign,d.sum(),sum(Y[d]==1),sum(Y[d]<0))
    if np.any((Y<0)&(delta!=0)):
        raise ValueError("incomplete discordant outcomes")
    print("gain mean and half widths",summary(A,gain(A,Y,delta,mu)))
    out=[]
    for bits in product((0,1),repeat=int(sum(Y<0))):
        v=Y.copy()
        v[Y<0]=bits
        err=lambda q:(q[np.arange(len(A)),A]-v)**2
        diff=err(p)-err(ref)
        out.append([*summary(A,diff),diff[delta!=0].mean(),diff[delta==0].mean(),
                    (err(p)-err(mu)).mean()])
    print("Brier range",np.min(out,axis=0),np.max(out,axis=0))


def report(name):
    data=load(name)
    a,y,x=data
    print(name,np.bincount(a),sum(y<0),sum(y[~halves(a,1620)]<0))
    if name=="pbc":
        mayo(data)
    scores=np.asarray([list(run(data,i)) for i in range(1620,1721)])
    for j in range(2):
        print(scores[0,j].round(5))
        r=scores[1:,j]
        print("higher,same,lower,unclear",stability(r))
        print("better,lower,both,both robust",sum(r[:,2]<0),sum(r[:,4]<0),
              sum((r[:,2]<0)&(r[:,4]<0)),sum((r[:,2]<0)&(r[:,4]<0)&(r[:,6]<0)))


if __name__=="__main__":
    for name in SOURCES:
        report(name)

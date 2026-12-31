"""Paired internal holdout evaluation. Choices in rule_plan.md."""
from contextlib import closing
from io import BytesIO
from statistics import NormalDist
import numpy as np
import openpyxl
from scipy.special import expit
from members import download

Z = [NormalDist().inv_cdf(1-.025/k) for k in (1,12)]


def load():
    with closing(openpyxl.load_workbook(BytesIO(download("s010.xlsx")),read_only=True)) as book:
        stream=book["data"].values
        next(stream)
        d=np.asarray([[r[j] for j in (1,34,38,5,8,7,11,23)] for r in stream],float)
    a=d[:,0].astype(int)
    if (not np.isfinite(d).all() or not np.isin(d[:,[0,1,2,6,7]],[0,1]).all()
        or [tuple(d[a==i,1:3].sum(0)) for i in (0,1)]!=[(242,285),(195,257)]):
        raise ValueError("trial mapping changed")
    return a,d[:,1:3],d[:,3:]


def halves(a,seed):
    rng=np.random.default_rng(seed)
    train=np.zeros(len(a),bool)
    for i in (0,1):
        ids=rng.permutation(np.flatnonzero(a==i))
        train[ids[:len(ids)//2]]=True
    return train


def design(x,a,interact):
    base=np.column_stack((np.ones(len(a)),a,x))
    return np.column_stack((base,a[:,None]*x)) if interact else base


def logistic(x,a,y,test,interact):
    m=x.mean(0)
    s=x.std(0)
    s[s==0]=1
    X=design((x-m)/s,a,interact)
    penalty=np.full(X.shape[1],4.)
    penalty[:2]=0
    penalty[2+x.shape[1]:]=16
    b=np.zeros(len(penalty))
    for _ in range(60):
        p=expit(X@b)
        H=X.T@((p*(1-p))[:,None]*X)+np.diag(penalty)
        step=np.linalg.solve(H,X.T@(p-y)+penalty*b)
        b-=step
        if np.max(abs(step))<1e-10:
            break
    else:
        raise ValueError("fit did not converge")
    return np.column_stack([expit(design((test-m)/s,np.full(len(test),g),interact)@b)
                            for g in (0,1)])


def predictions(x,a,y,test):
    means=np.array([y[a==i].mean() for i in (0,1)])
    bins=np.array([32,23,3,1,1])
    code=lambda v:(v>=bins)@(2**np.arange(5))
    key=code(x)*2+a
    den=np.bincount(key,minlength=64).reshape(32,2)
    num=np.bincount(key,weights=y,minlength=64).reshape(32,2)
    cells=np.divide(num,den,out=np.tile(means,(32,1)),where=den>0)
    return dict(overall=np.tile(means,(len(test),1)),cells=cells[code(test)],
                additive=logistic(x,a,y,test,False),interaction=logistic(x,a,y,test,True))


def choice(p):
    return .5+.5*np.sign(p[:,1]-p[:,0])


def gain(a,y,delta,mu):
    # delta is change in probability of choosing the programmed arm.
    prop=np.bincount(a)/len(a)
    eps=y-mu[np.arange(len(a)),a]
    return delta*(mu[:,1]-mu[:,0]+(2*a-1)*eps/prop[a])


def summary(a,v):
    se=np.sqrt(sum((a==i).sum()*v[a==i].var(ddof=1) for i in (0,1)))/len(a)
    return np.array([v.mean(),*(k*se for k in Z)])


def evaluate(data,seed):
    a,Y,x=data
    tr=halves(a,seed)
    A=a[~tr]
    for j,label in enumerate(("birth","pregnancy")):
        y=Y[~tr,j]
        p=predictions(x[tr],a[tr],Y[tr,j],x[~tr])
        err=lambda q:(q[np.arange(len(y)),A]-y)**2
        ref=p["overall"]
        for name,q in p.items():
            delta=choice(q)-choice(ref)
            yield label,name,choice(q).mean(),abs(delta).mean(),err(q).mean(),*summary(A,err(q)-err(ref)),*summary(A,gain(A,y,delta,p["additive"])),gain(A,y,delta,ref).mean()


def report(data):
    for row in evaluate(data,1620):
        print(*row[:2],np.round(row[2:],6))
    runs=np.array([[row[2:] for row in evaluate(data,i)] for i in range(1621,1721)])
    for j,row in enumerate(evaluate(data,1620)):
        d=runs[:,j]
        print(*row[:2],np.round(d[:,[3,6]].mean(0),5),sum(d[:,3]<0),sum(d[:,6]>0),
              sum((d[:,3]<0)&(d[:,6]<0)))



def secondary(data):
    a,Y,x=data
    tr=halves(a,1620)
    A=a[~tr]
    for j in range(2):
        y=Y[~tr,j]
        p=predictions(x[tr],a[tr],Y[tr,j],x[~tr])
        delta=choice(p['interaction'])-choice(p['cells'])
        print("interaction versus cells",summary(A,gain(A,y,delta,p['additive'])))
        print("decisions",[(k,tuple(np.unique(choice(q),return_counts=True)[1])) for k,q in p.items()])

if __name__=="__main__":
    trial=load()
    report(trial)
    secondary(trial)

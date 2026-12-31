"""Pairwise projection and district holdout on the public mlmRev survey."""
import csv
import hashlib
import io
from pathlib import Path
import sys
import urllib.request

import numpy as np
from scipy.special import expit
from paired_logit import design, events, fit

URL='https://vincentarelbundock.github.io/Rdatasets/csv/mlmRev/Contraception.csv'
SHA='dd76de5f4f1fb57081b01ef0f81581cd928ad545d13feb8bf7d337d71e690034'
LEVELS=['0','1','2','3+']


def read(folder):
    path=folder/'bd_use.csv'
    raw=path.read_bytes() if path.exists() else urllib.request.urlopen(URL,timeout=45).read()
    if hashlib.sha256(raw).hexdigest()!=SHA:
        raise ValueError('source changed')
    groups={}
    for row in csv.DictReader(io.StringIO(raw.decode())):
        if any(row[k] in ('','NA') for k in ('district','urban','use','livch','age')):
            continue
        i=2*LEVELS.index(row['livch'])+['Y','N'].index(row['urban'])
        j=['Y','N'].index(row['use'])
        groups.setdefault(row['district'],np.zeros((8,2),dtype=int))[i,j]+=1
    data=np.stack(list(groups.values()))
    if data.sum()!=1934 or len(data)!=60:
        raise ValueError('complete sample changed')
    return data


def projection(strata,target):
    """Return number of completions and sharp ranges on each free count."""
    if any(not (0<h<n and 0<=u<=n) for n,h,u in strata):
        raise ValueError('invalid or empty group')
    lo=[max(0,h+u-n) for n,h,u in strata]
    hi=[min(h,u) for n,h,u in strata]
    low=sum(lo)
    high=sum(hi)
    if not low<=target<=high:
        raise ValueError('infeasible total')
    # Count bounded compositions after shifting to zero. Sliding window
    # computes each coefficient once per stratum with arbitrary-size integers.
    left=target-low
    dp=[1]+[0]*left
    for a,b in zip(lo,hi):
        acc=0
        new=[]
        width=b-a+1
        for i,v in enumerate(dp):
            acc+=v
            if i>=width:
                acc-=dp[i-width]
            new.append(acc)
        dp=new
    return dp[-1],[(max(a,target-high+b),min(b,target-low+a)) for a,b in zip(lo,hi)]


def witness(strata,target,observed):
    rem=target
    cells=[]
    for i,s in enumerate(strata):
        _,bounds=projection(strata[i:],rem)
        a,b=bounds[0]
        x=b if observed[i]==a else a
        cells.append(x)
        rem-=x
    return cells


def metrics(test,p):
    yes,no=test.T
    return np.array([-no@np.log(p)-yes@np.log1p(-p),no@((1-p)**2)+yes@(p**2)])


def evaluate(data,X):
    full=data.sum(axis=0)
    train=full-data
    alpha=0.5 if np.any(train==0) else 0
    print('pseudo_per_outcome',alpha)
    for name,folds in [('training',[(full,full)]),('district',zip(train,data))]:
        losses=[]
        sizes=[]
        for tr,te in folds:
            n=tr.sum(axis=1)+2*alpha
            y=tr[:,1]+alpha
            probs=[expit(X@fit(X,n,y)),y/n]
            losses.append([metrics(te,p) for p in probs])
            sizes.append(te.sum())
        losses=np.array(losses)
        print(name,'pooled loss and Brier',np.round(losses.sum(axis=0)/sum(sizes),8).tolist())
        if name=='district':
            district=losses[:,:,0]/np.array(sizes)[:,None]
            print('equal district loss',district.mean(axis=0).round(8).tolist())
            print('wins additive, separate',[(district[:,i]<district[:,1-i]).sum().item() for i in range(2)])


def main(data):
    full=data.sum(axis=0)
    strata=[(int(a.sum()+b.sum()),int(a.sum()),int(a[1]+b[1])) for a,b in zip(full[::2],full[1::2])]
    observed=full[::2,1].tolist()
    target=sum(observed)
    count,bounds=projection(strata,target)
    print('completions',count)
    X,n=design(strata)
    other=witness(strata,target,observed)
    y=full[:,1]
    alt=np.array(events(strata,other))
    if (not np.array_equal(y,events(strata,observed)) or observed==other or
        not np.array_equal(X.T@y,X.T@alt) or not np.allclose(fit(X,n,y),fit(X,n,alt),atol=1e-9,rtol=0)):
        raise ValueError('invariance failed')
    print('alternative',other,'same fit')
    print('living_children n urban nonusers urban_nonusers lower_pp observed_pp upper_pp')
    for label,(m,h,u),x,(a,b) in zip(LEVELS,strata,observed,bounds):
        if not a<=x<=b:
            raise ValueError('observed table outside bounds')
        print(label,m,h,u,x,*(round(100*(j/h-(u-j)/(m-h)),3) for j in (a,x,b)))
    evaluate(data,X)


if __name__=='__main__':
    main(read(Path(sys.argv[1])))

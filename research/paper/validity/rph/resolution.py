"""Resolution stress test. Each row is (assignment, pregnancy, loss, baseline code)."""
from contextlib import closing
from io import BytesIO
from scipy.stats import hypergeom
import openpyxl
import numpy as np
from members import download

FIELDS = ("age >=32","BMI >=23","duration >=3","secondary infertility","freeze-all")
MASKS = (0,1,3,7,15,31)


def records():
    with closing(openpyxl.load_workbook(BytesIO(download("s010.xlsx")),read_only=True)) as book:
        stream=book["data"].values
        next(stream)
        data=[]
        for r in stream:
            flags=(r[5]>=32,r[8]>=23,r[7]>=3,r[11],r[23])
            if any(x not in (0,1) for x in flags) or not 0<=r[39]<=r[38]<=1:
                raise ValueError("non-binary or missing")
            data.append((r[1],r[38],r[39],sum(int(x)<<j for j,x in enumerate(flags))))
    out=np.array(data,dtype=int)
    if tuple((int(sum(out[:,0]==a)),int(out[out[:,0]==a,1].sum())) for a in (0,1))!=(
            (448,285),(454,257)):
        raise ValueError("source margins changed")
    return out


def rates(a,y,z):
    # Rows are cells, columns natural and programmed.
    key=2*z+a
    n=np.bincount(key,minlength=64).reshape(32,2)
    e=np.bincount(key,weights=y,minlength=64).reshape(32,2)
    p=np.divide(e,n,out=np.zeros_like(e),where=n>0)
    return n,p


def plugin(a,y,z):
    n,p=rates(a,y,z)
    support=n.min(axis=1)>0
    w=n.sum(axis=1)/len(a)
    d=p[:,0]-p[:,1]
    # A cell with only one observed arm contributes zero to a lower bound.
    return np.dot(w,abs(d)*support),w[~support].sum(),int(support.sum())


def learn(a,y,z):
    n,p=rates(a,y,z)
    return np.sign(p[:,0]-p[:,1])*(n.min(axis=1)>0)


def evaluate(a,y,z,rule):
    scores=rule[z]*y
    return scores[a==0].mean()-scores[a==1].mean()


def exact_noise(a,y,z):
    # Under arm-wise permutation, counts in each cell have hypergeometric
    # margins. Linearity of expectation does not require independent cells.
    size,_=rates(a,y,z)
    total=np.bincount(a)
    events=np.bincount(a,weights=y).astype(int)
    ans=0.
    for n,m in size:
        if min(n,m)==0:
            continue
        u,v=hypergeom(total,events,[n,m]).support()
        i,j=[np.arange(x,b+1) for x,b in zip(u,v)]
        pi=hypergeom.pmf(i,total[0],events[0],n)
        pj=hypergeom.pmf(j,total[1],events[1],m)
        ans+=(n+m)/len(a)*(pi @ abs(i[:,None]/n-j[None,:]/m) @ pj)
    return ans


def shuffled_codes(a,z,reps,seed):
    rng=np.random.default_rng(seed)
    out=np.empty((reps,len(a)),dtype=int)
    for arm in (0,1):
        idx=np.flatnonzero(a==arm)
        out[:,idx]=rng.permuted(np.broadcast_to(z[idx],(reps,len(idx))),axis=1)
    return out


def crossfit(a,y,z,reps,seed):
    # Every row scored by a rule trained on the opposite half. All masks
    # use the same splits. Negative values are valid scores.
    rng=np.random.default_rng(seed)
    for _ in range(reps):
        train=np.zeros(len(a),dtype=bool)
        for arm in (0,1):
            idx=rng.permutation(np.flatnonzero(a==arm))
            train[idx[:len(idx)//2]]=True
        pred=np.zeros(len(a))
        for fit in (train,~train):
            pred[~fit]=learn(a[fit],y[fit],z[fit])[z[~fit]]
        yield evaluate(a,y,np.arange(len(a)),pred)


def run(data,reps=2000,seed=161):
    a,y,_,z=data.T
    shuffled=shuffled_codes(a,z,reps,seed)
    for mask in range(32):
        x=z&mask
        point,missing,cells=plugin(a,y,x)
        expected=exact_noise(a,y,x)
        scores=np.array(list(crossfit(a,y,x,200,seed+1)))
        if mask in MASKS:
            null=np.array([plugin(a,y,s)[0] for s in shuffled&mask])
            # Preserve the same outcome splits in each negative control.
            held_null=np.array([np.mean(list(crossfit(a,y,s,20,seed+1)))
                                for s in shuffled[:200]&mask])
            print(mask,cells,*(round(float(u),5) for u in
                  (missing,point,expected,null.mean(),*np.quantile(null,[.025,.5,.975]),
                   scores.mean(),scores[:20].mean(),*np.quantile(held_null,[.025,.5,.975]))))
        yield mask,point,expected,scores.mean()


def positive(data):
    # Synthetic direction reversal with exactly balanced marginal rates.
    # Preserve trial arm sizes and profile distribution only.
    a,_,_,z=data.T
    rng=np.random.default_rng(163)
    y=np.zeros(len(a),dtype=int)
    for g in (0,1):
        ix=np.flatnonzero(a==g)
        rank=((z[ix]&1)==g).astype(float)+rng.random(len(ix))
        y[ix[rank.argsort()[:len(ix)//2]]]=1
    return y.mean(),plugin(a,y,z)[0],np.mean(list(crossfit(a,y,z,200,162)))


if __name__=="__main__":
    data=records()
    print("synthetic",positive(data))
    results=list(run(data))
    for k in range(6):
        sub=[r for r in results if r[0].bit_count()==k]
        print(k,len(sub),sum(p>e+1e-10 for _,p,e,_ in sub),
              min(r[3] for r in sub),max(r[3] for r in sub))

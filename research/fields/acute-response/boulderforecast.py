"""Public Zenodo trial. Python, curl, pandas, pyreadstat. Aggregate output only."""
from hashlib import sha256
from pathlib import Path
from subprocess import check_output
import sys
from tempfile import TemporaryDirectory
import pyreadstat

with TemporaryDirectory() as tmp:
    path=Path(sys.argv[1] if sys.argv[1:] else tmp)/'boulder.sav'
    if not sys.argv[1:]:
        path.write_bytes(check_output(['curl','-fsSL','--max-time','60',
            'https://zenodo.org/api/records/5645184/files/Repository_BPT%20CBT_Rohdaten.sav/content']))
    assert sha256(path.read_bytes()).hexdigest()=='219b8b8ba55f6ec3a687d644f5ce262bd5699efa6cd178e20525d6a8c99aaad7'
    d,m=pyreadstat.read_sav(str(path))
assert m.variable_value_labels['Gruppe_t0t1']=={1:'BPT',2:'CBT'}
from itertools import permutations
import numpy as np

def scores(t,k,n):
    names=[f't{t}{k}{i}' for i in range(1,n+1)]
    if t==4 and k=='phq':
        names[0]='t4sphq1'
    return d[names].to_numpy()

scales=[[scores(t,k,n) for t in (0,1,4)] for k,n in [('phq',9),('sigma_',10)]]
ok=np.isfinite(np.column_stack(sum(scales,[]))).all(axis=1)
scales=[[a[ok] for a in scale] for scale in scales]
N=int(ok.sum())
assert N==119
X=np.column_stack([np.ones(N),d.Gruppe_t0t1.to_numpy()[ok]]+
                  [a.sum(1) for scale in scales for a in scale[:2]])
indices=[[0,1,2,3,4,6,8],[7,0,3,6,4,5,9]]
aligned=[[a[:,idx] for a in scale] for scale,idx in zip(scales,indices)]

def loo(x,y):
    # Ordinary least squares leave-one-out predictions using the hat diagonal.
    q=np.linalg.qr(x,mode='reduced')[0]
    assert np.linalg.matrix_rank(x)==x.shape[1]
    den=1-(q*q).sum(1)
    assert den.min()>1e-7
    return y-(y-q@(q.T@y))/den[:,None]

def center(a):
    return a-a.mean(axis=1,keepdims=True)

def loss(y,pred):
    return ((y-pred)**2).mean(axis=1)

def compare(y,base,new):
    b,f=loss(y,base),loss(y,new)
    print('MSE',round(b.mean(),5),round(f.mean(),5),'gain %',round(100*(1-f.mean()/b.mean()),3),
          'better',sum(f<b),'of',N)

for target in range(2):
    y=aligned[target][2]
    base=loo(X,y)
    for source in [1-target,target]:
        # One candidate forecast for every pair of predictor and target domains.
        fits=[]
        for i in range(7):
            extra=[a[:,i] for a in aligned[source][:2]]
            fits.append(loo(np.column_stack([X,*extra]),y))
        fits=np.stack(fits,axis=1)
        def predict(order):
            change=fits[:,order,range(7)]-base
            return base+center(change)
        pred=predict(list(range(7)))
        assert np.allclose(pred.sum(1),base.sum(1))
        print('target',target,'source',source)
        compare(y,base,pred)
        err=loss(y,pred).mean()
        print('maps as good',sum(loss(y,predict(order)).mean()<=err+1e-12 for order in permutations(range(7))))
        print('per item %',np.round(100*(1-((y-pred)**2).sum(0)/((y-base)**2).sum(0)),1))

# Pool the two item coefficients across domains, retaining domain-specific
# intercepts and controls. Compute every transformation on training rows.
for k in (7,6):
    for target in (0,1):
        y=aligned[target][2][:,:k]
        base=loo(X,y)
        for source in (1-target,target):
            features=[center(a[:,:k]) for a in aligned[source][:2]]
            pred=[]
            for h in range(N):
                tr=np.arange(N)!=h
                def residual(a):
                    return a-X@np.linalg.lstsq(X[tr],a[tr],rcond=None)[0]
                r=residual(y)
                assert np.allclose(y[h]-r[h],base[h])
                z=np.stack([residual(a) for a in features],axis=2)
                beta=np.linalg.lstsq(z[tr].reshape(-1,2),r[tr].ravel(),rcond=None)[0]
                pred.append(base[h]+z[h]@beta)
            pred=np.asarray(pred)
            assert np.allclose(pred.sum(1),base.sum(1))
            print('shared',k,target,source,end=' ')
            compare(y,base,pred)

# Separate total-score prediction. Residualize all items against controls,
# then select ridge shrinkage on training-only leave-one-out error.
Z=np.column_stack([a/maximum for scale,maximum in zip(scales,[3,6]) for a in scale[:2]])
for target in (0,1):
    y=scales[target][2].sum(1,keepdims=True)
    baseline=loo(X,y)
    pred=[]
    selected=[]
    for h in range(N):
        tr=np.arange(N)!=h
        x,z=X[tr],Z[tr]
        proj=np.linalg.pinv(x)
        r=z-x@(proj@z)
        u,s,v=np.linalg.svd(r,full_matrices=False)
        test=Z[h]-X[h]@(proj@z)
        a=proj@y[tr]
        e=y[tr]-x@a
        candidates=[]
        for lam in (0.1,1,10,100,1000,np.inf):
            shrink=s/(s*s+lam)
            leverage=(x*proj.T).sum(1)+(u*u)@(s*shrink)
            coef=shrink[:,None]*(u.T@e)
            mse=np.mean(((e-u@(s[:,None]*coef))/(1-leverage[:,None]))**2)
            candidates.append((mse,lam,X[h]@a+test@v.T@coef))
        _,lam,value=min(candidates,key=lambda z:z[0])
        pred.append(value)
        selected.append(lam)
    print('total',target,end=' ')
    compare(y,baseline,np.array(pred))
    print('penalties',np.unique(selected,return_counts=True))

# Fit in one arm and predict the other. Drop the constant arm label.
arm=d.Gruppe_t0t1.to_numpy()[ok]
x=np.delete(X,1,axis=1)
for target in (0,1):
    y=aligned[target][2]
    for source in (1-target,target):
        for train in (1,2):
            tr=arm==train
            def residual(a):
                return a-x@np.linalg.lstsq(x[tr],a[tr],rcond=None)[0]
            r=residual(y)
            z=np.stack([residual(center(a)) for a in aligned[source][:2]],axis=2)
            beta=np.linalg.lstsq(z[tr].reshape(-1,2),r[tr].ravel(),rcond=None)[0]
            print('transfer',target,source,train,round(100*(1-np.mean((r[~tr]-z[~tr]@beta)**2)/np.mean(r[~tr]**2)),2))

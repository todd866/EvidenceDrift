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
import numpy as np

def items(t,k,n):
    return d[[f't{t}{k}{i}' for i in range(1,n+1)]].to_numpy()

A=d.Gruppe_t0t1.to_numpy().astype(int)-1  # BPT 0, CBT 1
p,m=items(0,'phq',9),items(0,'sigma_',10)
X=np.column_stack([np.ones(len(A)),p.sum(1),m.sum(1)])
Z=np.column_stack([p/3,m/6])
Y=np.column_stack([items(1,'sigma_',10).sum(1),items(1,'phq',9).sum(1)])
obs=np.isfinite(Y[:,0])
assert np.array_equal(obs,np.isfinite(Y[:,1]))
assert np.isfinite(Z).all() and list(np.bincount(A[obs]))==[72,68]
N=len(A)
assert N==156
grid=(1,10,100)
scale=np.array([60,27])

def fit(train,test):
    # Separate models by arm. Residualize item scores against both baseline totals.
    x,z,y=X[train],Z[train],Y[train]
    h=np.linalg.pinv(x)
    base=X[test]@(h@y)
    r=z-x@(h@z)
    q=Z[test]-X[test]@(h@z)
    gram=r.T@r
    out=[base]
    for lam in grid:
        out.append(base+q@np.linalg.solve(gram+lam*np.eye(19),r.T@(y-x@(h@y))))
    return np.stack(out)

def run(seed):
    pred=np.full((4,N,2,2),np.nan)
    for fold in np.array_split(np.random.default_rng(seed).permutation(N),5):
        train=obs.copy()
        train[fold]=False
        for a in (0,1):
            pred[:,:,a,:][:,fold,:]=fit(train&(A==a),fold)
    assert np.isfinite(pred).all()
    # Only the predicted post-treatment MADRS selects therapy, including for PHQ evaluation.
    rules=pred[:,:,:,0].argmin(axis=2)
    rules=np.vstack((rules,np.zeros(N,int),np.ones(N,int)))
    assert rules.shape==(6,N)
    rows=np.arange(N)
    mse=((pred[:,rows,A][:,obs]-Y[obs])**2).mean(axis=1)
    # Common augmented inverse-probability score with working probability 1/2.
    mu=pred[0]
    match=(rules==A)[:,:,None]
    fitted=mu[rows,rules]
    score=fitted+2*match*(Y-mu[rows,A])
    means=score[:,obs].mean(axis=1)
    # Range of paired score differences over held-out missing outcomes. No refit.
    zero=fitted-2*match*mu[rows,A]
    simple=np.array([Y[obs&(a==A)].mean(0) for a in rules])
    # Keep the same unknown outcome for each person across every partition.
    known=np.where(obs[None,:,None],score,zero)
    return mse,means,(rules!=rules[0]).sum(1),rules.sum(1),simple,known.mean(1),2*match[:,~obs].astype(float),rules

results=list(zip(*(run(s) for s in range(100))))
mse,means,switch,cbt,simple,intercept,slope,rules=map(np.array,results)
def bounds(k):
    b=intercept.mean(0)
    w=slope.mean(0)
    shift=(w-w[k])*scale/N
    return [b-b[k]+fn(shift,0).sum(1) for fn in (np.minimum,np.maximum)]
lo,hi=bounds(0)
print('missing range vs always BPT',np.round(np.column_stack([a[:,0] for a in bounds(4)]),3))
print('simple comparison',np.round(simple.mean(0),3))
print('score range vs totals',np.round(np.column_stack([lo[:,0],hi[:,0]]),3))
print('unstable choices',((rules.min(0)!=rules.max(0))).sum(1))
print('mean MADRS advantage vs always BPT and partition SD',
      np.round((means[:,:,0]-means[:,4:5,0]).mean(0),3),
      np.round((means[:,:,0]-means[:,4:5,0]).std(0),3))
print('observed baseline, item penalties 1,10,100, always BPT, always CBT')
for x in [mse,means,switch,cbt]:print(np.round(x.mean(0),4))
print('differences relative to totals')
for k in range(1,4):
    delta=means[:,k]-means[:,0]
    print(grid[k-1],np.round(np.percentile(delta,[0,50,100],axis=0),3),
          'lower MSE',(mse[:,k]<mse[:,0]).sum(0),'lower score',(delta<0).sum(0),
          'lower MSE worse decision',((mse[:,k]<mse[:,0])&(delta>0)).sum(0))
print('CBT chosen on 20 through 80 partitions',((rules.sum(0)>=20)&(rules.sum(0)<=80)).sum(1))
print('penalty 10 versus 1, lower MADRS error but higher score',
      ((mse[:,2,0]<mse[:,1,0])&(means[:,2,0]>means[:,1,0])).sum())
assert np.allclose(simple[:,4],Y[obs&(A==0)].mean(0))
assert np.allclose(simple[:,5],Y[obs&(A==1)].mean(0))
assert np.allclose(lo[0],0) and np.allclose(hi[0],0)
assert (lo<=hi).all()

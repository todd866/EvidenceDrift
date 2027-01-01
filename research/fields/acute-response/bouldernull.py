"""Re-evaluate boulderchoice.py under 499 shuffled labels per design."""
from pathlib import Path
from hashlib import sha256
from contextlib import redirect_stdout
from io import StringIO
import runpy
import numpy as np

source=Path(__file__).with_name('boulderchoice.py')
assert sha256(source.read_bytes()).hexdigest()=='c38818ecbad6e3123316693f6b7a4c37163dddb4ae047c3e12bfae044ec755ae'
with redirect_stdout(StringIO()):
    prev=runpy.run_path(str(source))
X,Z,Y,A,obs=[prev[k] for k in ('X','Z','Y','A','obs')]
W=np.column_stack([X,Z])[obs]
y=Y[obs,0]
a=A[obs]
n=len(a)
folds=np.empty((100,len(A)),int)
for seed in range(100):
    for f,ix in enumerate(np.array_split(np.random.default_rng(seed).permutation(len(A)),5)):
        folds[seed,ix]=f
folds=folds[:,obs]+5*np.arange(100)[:,None]
train=(np.arange(500)[:,None]!=folds[np.arange(500)//5]).astype(float)
# Sufficient statistics for 500 fits per arm. Leave the first three columns unpenalized.
outer=(W[:,:,None]*np.column_stack([W,y])[:,None,:]).reshape(n,-1)
pen=np.diag([0.]*3+[1.]*19)
rows=np.arange(n)
pairs=[(i,j) for i in range(4) for j in range(4) if i!=j]

def replay(labels):
    pred=np.empty((4,2,100,n))
    for arm in (0,1):
        cross=(train@(outer*(labels==arm)[:,None])).reshape(500,22,23)
        for k,lam in enumerate([0,1,10,100]):
            size=22 if k else 3
            mat=cross[:,:size,:size]+lam*pen[:size,:size]
            coef=np.linalg.solve(mat,cross[:,:size,-1:])[:,:,0]
            pred[k,arm]=np.einsum('sij,ij->si',coef[folds],W[:,:size])
    pick=pred.argmin(axis=1)
    actual=pred[:,labels,:,rows].transpose(1,2,0)
    mse=((actual-y)**2).mean(2)
    base=pred[0]
    fitted=np.where(pick==0,base[0],base[1])
    val=(fitted+2*(pick==labels)*(y-actual[0])).mean(2)
    hits=np.array([((mse[i]<mse[j])&(val[i]>val[j])).sum() for i,j in pairs])
    return mse,val,np.array([hits[pairs.index((2,1))],hits.max(),
        val[2].mean()-val[1].mean(),mse[1].mean()-mse[2].mean()])

m,v,real=replay(a)
for name,mat in [('mse',m),('means',v)]:
    np.testing.assert_allclose(mat,prev[name][:,:4,0].T,atol=1e-8,rtol=0)
print('observed',real,flush=True)
assert real[0]==66
for scheme,strata in enumerate([np.zeros(n),X[obs,2]//5]):
    rng=np.random.default_rng(270101+scheme)
    groups=[np.flatnonzero(strata==key) for key in np.unique(strata)]
    sims=[]
    for rep in range(499):
        shuffled=a.copy()
        for g in groups:
            shuffled[g]=rng.permutation(a[g])
        sims.append(replay(shuffled)[2])
    sims=np.array(sims)
    print('scheme',scheme,'median',np.median(sims,0),'at least observed',(sims>=real).sum(0),
          'any pair >= 66',sum(sims[:,1]>=66),'quantiles',np.quantile(sims[:,0],[.025,.975]),flush=True)

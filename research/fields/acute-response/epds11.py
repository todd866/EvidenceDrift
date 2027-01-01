"""Audit public teaching files. Optional directory containing the four pinned downloads."""
from hashlib import sha256
from pathlib import Path
from subprocess import check_output
from sys import argv
from tempfile import TemporaryDirectory
from itertools import combinations
import numpy as np
import pyreadr,pyreadstat
from scipy.special import expit
from scipy.stats import fisher_exact

if not __debug__:raise RuntimeError("Assertions required")
tmp=TemporaryDirectory()
root=Path(argv[1]) if len(argv)>1 else Path(tmp.name)
ucla='https://stats.oarc.ucla.edu/wp-content/uploads/2016/02/'
def fetch(name,sha,url=None):
    path=root/name
    if len(argv)==1:
        path.write_bytes(check_output(['curl','-fsSL',url or ucla+name]))
    assert sha256(path.read_bytes()).hexdigest()==sha
    return str(path)
d=pyreadr.read_r(fetch('greg.rda','bf21e6432bc714f331c929fd067bc2f8b7d6d764b8e0a999873f985399a11ff8',
    'https://raw.githubusercontent.com/cran/glmtoolbox/71ef0a62a2da8c8af85209358449c236f527eb58/data/depression.rda'))['depression']
a=pyreadstat.read_sav(fetch('depress-3.sav','a16ade721ef277cf8d8df2c4860af57e0737e36e546620cd0be94a4fe36d95b2'))[0]
b=pyreadstat.read_sav(fetch('depressed01.sav','44e0ecd3270bc264d88e211a847cf3ccf42e5784ff9cadae02cef364f403dd75'))[0]
fetch('gee42.gif','1232110d01c26622a3091e80d7e2c3a60d349cfe40233b4751e3d06880cfd866')
d['group']=d.group.astype(str).map({'placebo':0,'oestrogen':1})
v=d.pivot(index=['subj','group'],columns='visit',values='dep').sort_index()
x=a.set_index(['subj','group'])[['pre']+['dep'+str(i) for i in range(1,7)]].sort_index()
assert v.columns.tolist()==[-1,1,2,3,4,5,6]
x.columns=v.columns
assert x.equals(v) and v.shape==(61,7) and d.subj.nunique()==61
m=d[d.visit>0].merge(b,on=['subj','visit','group'],validate='one_to_one')
assert len(m)==len(b)==366
for k in ['dep','depressd']:assert m[k+'_x'].equals(m[k+'_y'])
t=b.dropna(subset=['dep']).copy()
assert len(t)==295 and (t.depressd==t.dep.gt(11)).all()
edge=t[t.dep.eq(11)]
assert len(edge)==13 and edge.subj.nunique()==9 and edge.group.sum()==11
print('fractional scores',sum(d.dep.dropna()%1!=0))
# Independence working correlation. Bernoulli score and subject sandwich variance.
X=np.column_stack([np.ones(len(t)),t.visit,t.group])
for y in (t.depressd.to_numpy(),t.dep.ge(11).to_numpy(dtype=float)):
    beta=np.zeros(3)
    for _ in range(30):
        p=expit(X@beta)
        bread=np.linalg.inv((X.T*(p*(1-p)))@X)
        step=bread@X.T@(y-p)
        if max(abs(step))<1e-11:break
        beta+=step
    assert max(abs(step))<1e-11
    U=np.array([X[ix].T@(y-p)[ix] for ix in [t.subj.to_numpy()==s for s in t.subj.unique()]])
    se=np.sqrt(np.diag(bread@U.T@U@bread))
    print('coefficients, robust SE, group OR and CI',beta,se,np.exp(beta[2]+se[2]*np.array([0,-1.96,1.96])))
    if y.sum()==t.depressd.sum():
        assert np.allclose(beta,[2.384,-.440,-1.607],atol=.00051)
        assert np.allclose(se,[.4957,.0821,.4985],atol=.000051)
# Every nonempty subset of months. Unknown if no observed failure but a required visit is missing.
groups=[v.xs(g,level=1).to_numpy() for g in [1,0]]
assert list(map(len,groups))==[34,27]
print('baseline and month one',[(g[:,:2].mean(0),g[:,:2].std(0,ddof=1)) for g in groups])
def bounds(g,months,rule):
    q=g[:,months]
    below=rule(q,11)
    return int(below.all(1).sum()),int((below|np.isnan(q)).all(1).sum())
allsets=[s for k in range(1,7) for s in combinations(range(1,7),k)]
for rule in (np.less,np.less_equal):
    results=[]
    for s in allsets:
        (lo,hi),(c,dmax)=[bounds(g,s,rule) for g in groups]
        gap=lo/34-c/27
        low=lo/34-dmax/27
        high=hi/34-c/27
        results.append([gap,low,high])
        if s in [(3,6),(6,),tuple(range(1,7))]:
            print(rule.__name__,s,(lo,hi),(c,dmax),np.round([gap,low,high],5))
            if len(s)==6:
                assert lo==hi and c==dmax
                assert (lo,c)==((4,1) if rule is np.less else (8,1))
                print('all visits Fisher',fisher_exact([[lo,34-lo],[c,27-c]]).pvalue)
    print('positive with missing as failure, positive for all completions',
          (np.array(results)>0).sum(0)[:2])
    assert tuple((np.array(results)>0).sum(0)[:2])==((63,50) if rule is np.less else (63,55))

"""SPOT metadata and synthetic survival check. No participant files."""
import hashlib
from io import BytesIO
from urllib.request import urlopen
import numpy as np
from scipy.optimize import root
from openpyxl import load_workbook

url = ('https://raw.githubusercontent.com/MHResearchNetwork/SPOT_Study/'
       'a14a3cefb706361ff17136e10a9274fdd3bf400f/analytic%20dataset%20description.xlsx')
with urlopen(url,timeout=20) as f:
    data=f.read()
assert hashlib.sha256(data).hexdigest()=='4af4b04ba4d47b177ee06f4b56484cfbbb21e15a3fb47c7e51de89f3a915ecd4'
fields=[r[0] for r in list(load_workbook(BytesIO(data)).active.values)[1:]]
print(fields)
assert len(fields)==15 and 'VISIT_SETTING' in fields and 'ENGAGE' in fields

# Score and observed information for distinct failures in order, no censoring.
def derivatives(beta,x):
    score=np.zeros_like(beta)
    info=np.zeros((len(beta),len(beta)))
    for i,event in enumerate(x):
        risk=x[i:]
        w=np.exp(risk@beta)
        w/=w.sum()
        mu=w@risk
        score+=event-mu
        info+=(risk.T*w)@risk-np.outer(mu,mu)
    return score,info

def fit(x):
    sol=root(lambda b: derivatives(b,x)[0],np.zeros(x.shape[1]))
    score,info=derivatives(sol.x,x)
    assert sol.success and max(abs(score))<1e-8 and min(np.linalg.eigvalsh(info))>0
    return np.exp(sol.x[0])

t=np.array([1,0,0,1,0,1,1,0])
print('common unadjusted HR',fit(t[:,None]))
for sites,target in [([0,1,1,1,0,1,0,0],-.5),([0,1,0,0,0,1,1,1],1.)]:
    s=np.array(sites)
    assert s.sum()==4 and s@t==2
    u=sum(derivatives(np.zeros(1),t[s==k,None])[0][0] for k in (0,1))
    hr=fit(np.c_[t,s])
    assert abs(u-target)<1e-8 and (hr-1)*u>0
    print('stratified score',round(u,4),'site-adjusted HR',hr)

"""TRIO Figure 3, targeted rows, systematic columns. Zero denotes no cancer detected."""
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
from urllib.request import urlopen
from hashlib import sha256
def verify(url,pin):
    with urlopen(url,timeout=40) as f:
        assert sha256(f.read()).hexdigest()==pin
verify('https://pmc-oa-opendata.s3.amazonaws.com/PMC7323919.1/PMC7323919.1.xml',
       'ccb99e1fb21082b6a67169ed3c5b02f5c33a6adb53db2c19954a8a1b8c48a494')
verify('https://www.mdc-berlin.de/system/files/document/cjc%202020.03.11.pdf',
       '5febdccea2415b49e3586845336d978473b1cdac36a385b6f55ef3fd41de5c01')
# Manual transcription of Figure 3 on slide 22.
m=np.array([[791,163,56,5,3,1],[74,157,50,6,2,0],[75,93,178,14,10,0],
            [22,19,36,22,9,0],[29,19,33,25,98,11],[8,3,6,1,15,69]])
assert m.sum(0).tolist()==[999,454,359,73,137,81]
assert m.sum(1).tolist()==[1019,289,370,108,215,102]
t,s=np.indices(m.shape)
def total(mask):return int(m[mask].sum())
for k in range(1,6):
    a,b=total(t>=k),total(s>=k)
    gain,loss=total((t>=k)&(s<k)),total((s>=k)&(t<k))
    print(k,a,b,gain,loss,gain-loss,gain+loss,total(np.maximum(t,s)>=k))
# Hold grade histograms of each method and their maximum, exact diagonal
# cells, and totals on either side of the diagonal fixed.
masks=[x==k for x in (t,s,np.maximum(t,s)) for k in range(6)]
masks+=[(s==k)&(t==k) for k in range(6)]+[t>s,t<s]
A=np.array(masks,dtype=int).reshape(-1,36)
target=A@m.ravel()
from fractions import Fraction
def rank(rows):
    basis={}
    for row in rows:
        v=list(map(Fraction,map(int,row)))
        for j,x in enumerate(v):
            if x==0:continue
            if j not in basis:
                basis[j]=[y/x for y in v]
                break
            v[:]=[y-x*z for y,z in zip(v,basis[j])]
    return len(basis)
assert rank(A)==21 and m.min()>=0
print('summaries',target,'rank',rank(A))
directions=[]
def extremes(mask,show=True):
    values=[]
    for sign in [1,-1]:
        fit=milp(sign*mask.ravel(),integrality=1,bounds=Bounds(0,2103),
                 constraints=LinearConstraint(A,target,target),options={'mip_rel_gap':0})
        assert fit.success
        x=np.rint(fit.x).astype(int)
        assert min(x)>=0 and np.array_equal(A@x,target)
        if np.array_equal(mask,(t==0)&(s>=3)): print(x.reshape(6,6).tolist())
        directions.append(x-m.ravel())
        values.append(int(x@mask.ravel()))
    if show:print(values[0],total(mask),values[1])
for mask in [(t==0)&(s>=3),(s==0)&(t>=3),(t<=1)&(s>=3),(s<=1)&(t>=3),abs(t-s)>=2]:
    extremes(mask)
# Verify that the nonnegative integer fiber attains the rank bound.
for row in np.eye(36,dtype=int):
    if rank(directions)==15:break
    extremes(row.reshape(6,6),False)
assert rank(directions)==15
print('affine dimension of convex hull',rank(directions))

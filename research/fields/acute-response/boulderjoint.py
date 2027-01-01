"""Public Zenodo trial. Python, curl, pandas, pyreadstat. Aggregate output only."""
from hashlib import sha256
from pathlib import Path
from subprocess import check_output
import sys
from tempfile import TemporaryDirectory
from fractions import Fraction as F
import pandas as pd
import pyreadstat

with TemporaryDirectory() as tmp:
    path=Path(sys.argv[1] if sys.argv[1:] else tmp)/'boulder.sav'
    if not sys.argv[1:]:
        path.write_bytes(check_output(['curl','-fsSL','--max-time','60',
            'https://zenodo.org/api/records/5645184/files/Repository_BPT%20CBT_Rohdaten.sav/content']))
    assert sha256(path.read_bytes()).hexdigest()=='219b8b8ba55f6ec3a687d644f5ce262bd5699efa6cd178e20525d6a8c99aaad7'
    d,m=pyreadstat.read_sav(str(path))
assert m.variable_value_labels['Gruppe_t0t1']=={1:'BPT',2:'CBT'}
x=pd.DataFrame({'arm':d.Gruppe_t0t1})
assert list(x.groupby('arm').size())==[79,77]
for t in [0,1,4]:
    for k,s,n,high in [('m','sigma_',10,6),('p','phq',9,3)]:
        cols=[f't{t}{s}{i}' for i in range(1,n+1)]
        if t==4 and k=='p':
            cols[0]='t4sphq1'
        assert ((d[cols]>=0)&(d[cols]<=high)|d[cols].isna()).all().all()
        x[k+str(t)]=d[cols].sum(axis=1,min_count=n)
assert (x[['m0','p0']]>0).all().all()

def response(h,k,t,pct):
    col=h[k+str(t)]
    return (100*col<=(100-pct)*h[k+'0']).astype('boolean').mask(col.isna())

def association(a,b):
    return F(int((a&b).sum()),int(a.sum()))-F(int((~a&b).sum()),int((~a).sum()))

for pct in [40,50,60]:
    counts=[]
    for arm,g in x.groupby('arm'):
        h=g.dropna()
        post,follow=[response(h,'m',t,pct)&response(h,'p',t,pct) for t in [1,4]]
        both=int((post&follow).sum())
        print(pct,arm,'complete,post,follow,both',len(h),int(post.sum()),int(follow.sum()),both)
        # An observed failure rules out joint success even if another score is missing.
        joint=response(g,'m',1,pct)&response(g,'p',1,pct)&response(g,'m',4,pct)&response(g,'p',4,pct)
        assert int(joint.sum())==both
        counts.append((both,int(joint.isna().sum()),len(g)))
    (a,b,n),(c,e,m)=counts
    flips=[(i,j) for i in range(b+1) for j in range(e+1) if (c+j)*n>(a+i)*m]
    print('success, unknown, total',counts,'range pp',100*(a/n-(c+e)/m),100*((a+b)/n-c/m))
    if pct==50:
        assert flips==[(0,10)]
        print('strict reversals',flips)

for times in [(1,),(4,),(1,4)]:
    contrasts=[]
    for arm,h in x.dropna().groupby('arm'):
        a,b=[pd.concat([response(h,k,t,50) for t in times],axis=1).all(axis=1) for k in 'mp']
        contrasts.append(association(a,b))
    print(times,'association by arm and difference, pp',
          [round(100*float(v),3) for v in contrasts+[contrasts[0]-contrasts[1]]])

for arm,h in x.dropna().groupby('arm'):
    def at(t,pct):
        return response(h,'m',t,pct)&response(h,'p',t,pct)
    lost=at(1,50)&~at(4,50)
    small=~response(h,'m',4,25)&~response(h,'p',4,25)
    print('post only, still >=40% on both, <25% on both at follow-up',arm,
          int(lost.sum()),int((lost&at(4,40)).sum()),int((lost&small).sum()))

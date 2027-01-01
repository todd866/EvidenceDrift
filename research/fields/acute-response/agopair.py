"""Screen V2 of doi:10.17632/83rthbp8ys.2, preserving missing and fractional data."""
from collections import defaultdict
from hashlib import sha256
from io import BytesIO
from pathlib import Path
from sys import argv
from subprocess import check_output
from zipfile import ZipFile
from openpyxl import load_workbook

if len(argv)>1:
    buf=Path(argv[1]).read_bytes()
else:
    data=check_output(['curl','-fsSL','https://data.mendeley.com/public-api/zip/83rthbp8ys/download/2'])
    with ZipFile(BytesIO(data)) as z:
            name,=[f for f in z.namelist() if f.endswith('.xlsx')]
            buf=z.read(name)
assert sha256(buf).hexdigest()=='16743cadb138a9fe35561c49c6c32aee382d236a49ae5063cce5385707c00afc'
sheet=load_workbook(BytesIO(buf),read_only=True,data_only=True)['DATA']
raw=list(sheet.values)
assert raw[2][11:13]==('Dropouts_total','Dropouts_sideeffects')
rows={i:r for i,r in enumerate(raw,1) if i>=4 and r[0]}
groups=defaultdict(dict)
for i,r in rows.items():
    groups[r[0]].setdefault(r[2],[]).append(i)


import numpy as np
import pymupdf
import re

path=Path(argv[2])/'app.pdf' if len(argv)>2 else None
pdf=path.read_bytes() if path else check_output(['curl','-fsSL','https://rcastoragev2.blob.core.windows.net/8ad9d9b084fd047cabeced50bc3d49f9/mmc1.pdf'])
assert sha256(pdf).hexdigest()=='82558eda4410aabb1547556278e321a80866955497a22a1a887b3ec3a12b127b'
doc=pymupdf.open(stream=pdf,filetype='pdf')
def drug(i): return rows[i][2].lower().split()[0]
names=sorted({drug(i) for i in rows}-{'placebo'})+['placebo']
assert len(names)==22 and names[12]=='mirtazapine' and names[18]=='venlafaxine'
eye=np.vstack((np.eye(21),np.zeros(21)))
def studies(k):
    out={}
    for g in groups.values():
        ids=sorted(sum(g.values(),[]))
        arms=defaultdict(lambda:[0,0])
        for i in ids:
            n,x=rows[i][3],rows[i][k]
            if not all(type(t) in (int,float) for t in (n,x)):continue
            assert 0<=x<=n and n>0
            arms[drug(i)][0]+=x
            arms[drug(i)][1]+=n
        if len(arms)<2:continue
        x,n=np.array(list(arms.values()),float).T
        c=.5 if np.any((x==0)|(x==n)) else 0
        v=1/(x+c)+1/(n-x+c)
        y=np.log((x+c)/(n-x+c))
        z=eye[[names.index(s) for s in arms]]
        out[ids[0]]=(z[1:]-z[0],y[1:]-y[0],np.diag(v[1:])+v[0])
    return out

for k,p in [(4,161),(11,165),(6,174),(12,178)]:
 def get(page,label):
    return np.array(re.search(label+r'\s*(-?[0-9]*\.\d+)\s+(\.\d+)',' '.join(doc[page-1].get_text().split())).groups(),float)
 goal=get(p,'Plac agom')
 ctl=get(p+1,'mirt sert')
 d=studies(k)
 tau2=ctl[1]**2-d[610][2][0,0]
 print(k,goal,tau2)
 pts={}
 for i,(x,y,v) in d.items():
    for z in range(len(y)):
        if np.array_equal(x[z],-eye[0]):pts[i]=(-y[z],v[z,z])
 print(list(pts))

 assert list(pts)==[4,7,10,12,14,17,20,25,41,45,48,51,54]
 assert pts[41]==pts[54] and tau2>0
 assert abs(ctl[0]-d[610][1][0])<1e-5
 a,b=np.array(list(pts.values())).T
 mask=(np.arange(1,2**13)[:,None]>>np.arange(13))&1
 both=mask[:,8]+mask[:,12]==2
 w=1/(b+tau2)
 precision=mask@w
 mu=(mask@(a*w))/precision
 se=precision**-.5
 one=2**12-2
 print('both / one',[(mu[j],se[j]) for j in [-1,one]])
 assert mask[one].sum()==12 and not mask[one,12]
 print('closest SE without both',se[~both].min(),'closest SE any proper subset',se[:-1].min())
 if k in [4,11]:
    assert abs(se[-1]-goal[1])<.00003 and abs(mu[-1]-goal[0])<.001
    assert se[:-1].min()>goal[1]+.001
    # Maximum common variance permitting a one-copy fit to the published SE.
    lo,hi=0,tau2
    for _ in range(60):
        mid=(lo+hi)/2
        if (1/(b[:-1]+mid)).sum()>goal[1]**-2: lo=mid
        else: hi=mid
    print('one-copy required tau2',hi,'control SE observed vs implied',ctl[1],np.sqrt(d[610][2][0,0]+hi))
    other=get(p,'agom dulo')
    assert abs(other[0]-d[37][1][0])<1e-5
    var2=other[1]**2-d[37][2][0,0]
    se2=(mask@(1/(b+var2)))**-.5
    print('agom dulo tau2',var2,'full SE, minimum partial SE',se2[-1],se2[:-1].min())
    assert var2>hi and abs(se2[-1]-goal[1])<.0003 and se2[:-1].min()>goal[1]+.001

def starts(x,y):
    return [min(sum(g.values(),[])) for g in groups.values()
            if {x,y}<={drug(i) for i in sum(g.values(),[])}]
assert starts('agomelatine','placebo')==list(pts)
assert starts('mirtazapine','sertraline')==[610]
assert starts('agomelatine','duloxetine')==[37]

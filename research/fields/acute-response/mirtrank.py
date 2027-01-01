"""Item contrasts, simultaneous intervals and determinants. Python, SciPy, openpyxl."""
from hashlib import sha256
from io import BytesIO
from itertools import combinations,product
from pathlib import Path
from urllib.request import urlopen
import sys
from openpyxl import load_workbook
from scipy.stats import t
import numpy as np

url='https://pmc-oa-opendata.s3.amazonaws.com/PMC11576391.1/mmc1.xlsx'
b=(Path(sys.argv[1])/'mhmmc1.xlsx').read_bytes() if sys.argv[1:] else urlopen(url,timeout=45).read()
assert sha256(b).hexdigest()=='e75a8891d266ea671cba33b7029377c2927fb96db2c030600d6607c1e5d6e5b0'
sheets=[list(w.values)[1:] for w in load_workbook(BytesIO(b),read_only=True,data_only=True)]
assert sum(map(len,sheets))==980
groups=['SSRI','Placebo','Venlafaxine','Amitriptyline']
idx=np.array(list(combinations(range(17),12)))
def intervals(m):
    out={}
    for co in groups:
        for day in [7,14,21,28,42,None]:
            rows=[r for r in sheets[0 if day else 2] if r[0]==co and
                  (day is None or r[4]==day) and 'sum' not in r[1]]
            assert [r[1] for r in rows]==[f'HDRS-{i}' for i in range(1,18)]
            assert all(r[3]=='MRZ' for r in rows)
            est,se,df=np.array([r[-8:-5] for r in rows]).T
            margin=(se+.00005)*t.ppf(1-.025/m,df)+.00005
            out[co,day]=np.column_stack((est-margin,est+margin))
    assert len(out)*17==408
    return out

def bounds(x,y):
    v=[a*b for a,b in product(x,y)]
    return min(v),max(v)
def det(x,y,i,j):
    a,b=bounds(x[i-1],y[j-1])
    c,d=bounds(x[j-1],y[i-1])
    return a-d,b-c
def scan(m):
    out=intervals(m)
    flags=[]
    for a,b in combinations(out,2):
        for i,j in combinations(range(1,18),2):
            l,h=det(out[a],out[b],i,j)
            if l>0 or h<0:flags.append((a,b,i,j,round(float(l),7),round(float(h),7)))
    print('family',m,'minors',len(flags),flags)
    return out
data=scan(408)
wide=scan(980)
for day in [None,42]:
    for co in groups:
        lo,hi=data[co,day][idx].sum(axis=1).T
        print('12-item sets',co,day,int(sum(hi<0)),int(sum(lo>0)),int(sum(lo<=0)-sum(hi<0)))
x,y=data['SSRI',None],data['Placebo',None]
for j in [0,1,15]: print(j+1,x[j],y[j])
# Check outward rational endpoints in thousandths for the Lean proof.
def inside(interval,l,h):return l<=1000*interval[0]<=1000*interval[1]<=h
assert inside(x[0],-47,261) and inside(x[1],-74,149) and inside(x[15],-318,-156)
assert inside(y[0],-489,-58) and inside(y[1],-430,-91) and inside(y[15],-163,18)
for j in (1,2):
    assert det(x,y,j,16)[1]<0
    assert det(wide['SSRI',None],wide['Placebo',None],j,16)[1]>0
# Constructive witness for six-week MMRM only, from a linear feasibility search.
# Each arm contrast scales the same vector by a different signed reciprocal.
profile=np.array([-.256,-.743,-.429,-1.672,-1.229,-.748,-2.387,-.486,-1.089,
                  -.945,-2.131,-1.366,-1.530,-1.209,-1.156,-.703,-.334])
for co,div in zip(groups,[10.655,5.401,-20,-20]):
    lo,hi=data[co,42].T
    fit=profile/div
    assert np.all((lo<fit)&(fit<hi))
    print('minimum clearance',co,min(min(fit-lo),min(hi-fit)))
for key in [('SSRI',None),('Placebo',21),('Placebo',28)]:
    print(key,wide[key][[0,15]])
assert inside(wide['SSRI',None][0],-55,269) and inside(wide['SSRI',None][15],-322,-151)
for day,L,H in [(21,-69,-156),(28,-86,-235)]:
    assert inside(wide['Placebo',day][0],-528,L) and inside(wide['Placebo',day][15],H,24)

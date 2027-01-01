"""NICE severity audit. Optional local B1 workbook and review B PDF."""
from collections import Counter
from hashlib import sha256
from io import BytesIO
from math import erfc,sqrt
from pathlib import Path
from subprocess import check_output
from sys import argv
import numpy as np
from openpyxl import load_workbook
from scipy.optimize import linprog
import pymupdf

def get(i,url,digest):
    raw=Path(argv[i]).read_bytes() if len(argv)>i else check_output(['curl','-fsSL',url])
    assert sha256(raw).hexdigest()==digest
    return raw
buf=get(1,'https://www.nice.org.uk/guidance/ng222/evidence/b1-clinical-evidence-tables-for-review-questions-2.12.2-excel-400716158871',
        '906f4bab77b5a35406733a6307156d436d04381c0b78c2f8b4759fe3b41bb892')
pdf=get(2,'https://www.nice.org.uk/guidance/ng222/evidence/b-treatment-of-a-new-episode-of-depression-pdf-11131004415',
        'fa6e79e6cd27d9f854745ff1f11d2bd23cde0919c1eea2b1ddfc239a30c469c3')
assert '70% of the study sample' in ' '.join(pymupdf.open(stream=pdf,filetype='pdf')[229].get_text().split())
w=load_workbook(BytesIO(buf),read_only=True,data_only=True)
s=list(w['Severity'].values)
b={r[0]:r for r in w['Primary endpoint outcomes'].values if type(r[5])==int}
cuts=dict(r[47:49] for r in s[5:18])
maxima={'HAMD17':52,'MADRS10':60}
def bounds(mu,sd,n,cut,top,more):
    x=np.arange(top+1,dtype=float)
    y=((x>=cut)==more).astype(float)
    A=np.array([np.ones_like(x),x,x*x])
    rhs=np.array([1,mu,mu*mu+sd*sd*(n-1)/n])
    out=[]
    for sign in [1,-1]:
        res=linprog(sign*y,A_eq=A,b_eq=rhs,method='highs')
        assert res.success and max(abs(A@res.x-rhs))<1e-5
        cert=res.eqlin.marginals
        assert max(A.T@cert-sign*y)<1e-6 and abs(rhs@cert-res.fun)<1e-6
        out.append(sign*res.fun)
    return out
def numeric(x):return type(x) in (float,int)
c=Counter()
rows={}
for j,r in enumerate(s[4:682],5):
    name,scale,mean,sd,n,flag,_,above,below=r[:9]
    if name not in b:continue
    c['linked']+=1
    if flag in ('YES','NO'):
        assert flag==b[name][2]
        c['mean']+=1
    if not numeric(above):continue
    more=flag=='YES'
    cut=cuts[scale]
    assert abs(above-.5*erfc((cut-mean)/(sd*sqrt(2))))<1e-7
    normal=above if more else below
    c.update(numeric=1,pass70=normal>=.7)
    if scale not in maxima:continue
    arms=[r[k:k+3] for k in range(10,25,3) if r[k+2]]
    if not all(numeric(m) and numeric(t) and t>0 and type(k)==int and k>1 for m,t,k in arms):
        print('skip',j,arms);continue
    assert sum(k for m,t,k in arms)==n
    lo,hi=np.sum([np.array(bounds(m,t,k,cut,maxima[scale],more))*k for m,t,k in arms],axis=0)/n
    rows[j]=(name,scale,arms,more,normal,lo,hi)
    c.update(scanned=1,high=normal>=.7,forced=lo>=.7-1e-8,
             uncertain=lo<.7-1e-8 and hi>=.7-1e-8,high_ambiguous=normal>=.7 and lo<.7-1e-8,
             no_majority=normal>=.7 and lo<.5-1e-8)
print(c)
for j in (347,348):print(j,rows[j])
for j,(name,scale,arms,more,p,l,h) in rows.items():
    if p>=.7 and l<.5:print('candidate',j,name,arms,round(p,3),round(float(l),3))
# Fixed synthetic histograms. Integer optimization found them. Check directly.
left=[{14:2,15:13,22:1,23:4,24:3,25:4,27:2},
      {15:15,20:1,22:1,24:1,25:9},{15:13,18:1,21:2,22:9,25:1}]
right=[{16:17,17:1,20:2,23:3,25:3,30:3},
       {16:12,18:6,19:4,20:1,30:4},{16:6,17:9,18:2,19:7,30:2}]
name,scale,arms,more,p,l,h=rows[456]
assert name=='Mynors-Wallis 1995' and more and cuts[scale]==16
def stats(hist):
    return tuple(sum(k*i**d for i,k in hist.items()) for d in range(3))
for a,b_arm,(m,t,n) in zip(left,right,arms):
    N,u,v=stats(a)
    assert stats(a)==stats(b_arm) and N==n
    assert abs(u/n-m)<.05 and abs(sqrt((v-u*u/n)/(n-1))-t)<.05
    print(N,u,v,m,t)
assert [sum(k for a in roster for i,k in a.items() if i>=16) for roster in (left,right)]==[39,82]
print('Gaussian',p)
# Independent normal approximation to the difference of HAM-D change effects.
cells=[r[k:k+3] for r in (b['Kranzler 2006_Group A'],b['Kranzler 2006_Group B']) for k in (32,66)]
assert cells==[(-10.8,6.5,89),(-9.6,7.8,100),(-6,5.4,70),(-7.2,5.7,69)]
effect=sum(m*i for (m,t,n),i in zip(cells,[-1,1,1,-1]))
se=sqrt(sum(t*t/n for m,t,n in cells))
print('benefit A minus B',effect,effect-1.96*se,effect+1.96*se,erfc(abs(effect/se)/sqrt(2)))

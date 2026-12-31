"""Recover integer candidates from Table 1. No clinician-level observations."""
from pathlib import Path
from xml.etree import ElementTree as E
from hashlib import sha256
from fractions import Fraction as F
from itertools import product
from math import log,exp,sqrt
import re,sys
raw=(Path(sys.argv[1])/'mhai.xml').read_bytes()
assert sha256(raw).hexdigest()=='ad92f56d2395868dd5635a4ed58371ecd4265b034c3ca6a5a89acd3fb390fc4e'
a=E.fromstring(raw)
rows=[[''.join(c.itertext()) for c in tr] for tr in next(a.iter('table-wrap')).iter('tr')]
def choices(cell):
    odds,p=map(F,re.findall(r'\d+\.\d+',cell))
    for n in range(1,421):
        x=round(p*n/100)
        if x<n and abs(F(100*x,n)-p)<=F(1,200) and abs(F(x,n-x)-odds)<=F(1,2000):
            yield x,n
def ratio(a,b):
    x,n=a
    y,m=b
    return F(y*(n-x),x*(m-y))
def matches(cells):
    a,b,c,d=cells
    return all(abs(ratio(x,y)-F(r))<=F(1,2000) for x,y,r in
               [(a,b,'9.000'),(c,d,'0.173'),(a,c,'1.236'),(b,d,'0.024')])
answers=[p for p in product(*(choices(cell) for r in rows[2:4] for cell in r[1:3]))
         if sum(n for x,n in p)==420 and matches(p)]
print('point-compatible',len(answers))
def compatible(a,b,interval):
    x,n=a
    y,m=b
    se=sqrt(1/x+1/(n-x)+1/y+1/(m-y))
    ci=[exp(log(ratio(a,b))+z*se) for z in [-1.96,1.96]]
    return all(abs(r-t)<.0005 for r,t in zip(ci,interval))
answers=[p for p in answers if compatible(*p[:2],(2.805,28.873)) and compatible(*p[2:],(.078,.383))]
print('interval compatible',answers)
assert len(answers)==1
for lo,hi in (answers[0][:2],answers[0][2:]):
    x,n=lo
    y,m=hi
    p,q=F(x,n),F(y,m)
    se=sqrt(1/x+1/(n-x)+1/y+1/(m-y))
    print('OR, Wald interval',float(ratio(lo,hi)),[exp(log(ratio(lo,hi))+z*se) for z in [-1.96,1.96]])
    print('RR, change',float(q/p),float(q-p))
    shared=(p*p+q*q)/2
    independent=((p+q)/2)**2
    assert shared-independent==(p-q)**2/4
    print('joint flips shared, independent, gap',float(shared),float(independent),float(shared-independent))
    print('bias-adjusted gap',float(shared-independent-(p*(1-p)/(n-1)+q*(1-q)/(m-1))/4))
r2=[[''.join(c.itertext()) for c in tr] for tr in list(a.iter('table-wrap'))[1].iter('tr')]
cells=answers[0]
def selfcounts(n,cell):
    o=F(re.search(r'\d+\.\d+',cell).group())
    return [k for k in range(n) if abs(F(k,n-k)-o)<=F(1,2000)]
report=[selfcounts(n,v) for (_,n),v in zip(cells,[c for r in r2[2:4] for c in r[1:3]])]
assert all(len(x)==1 for x in report)
print('self report',report)
ranges=[]
for (x,n),(y,) in zip(cells,report):
    ranges.append(range(max(0,x+y-n),min(x,y)+1))
print('minimum different',sum(abs(x-y) for (x,n),(y,) in zip(cells,report)))
joint=[None]*4
for left,right,ci in [(0,2,(.139,1.250)),(1,3,(5.471,31.687))]:
    def fidelity(k,j):
        x,n=cells[k]
        return (n-x-report[k][0]+2*j,n)
    matches_ci=[(j,h) for j,h in product(ranges[left],ranges[right])
                               if compatible(fidelity(left,j),fidelity(right,h),ci)]

    assert len(matches_ci)==1
    joint[left],joint[right]=matches_ci[0]
print('overlaps',joint)
a0,b0,c0,d0=[fidelity(k,j) for k,j in enumerate(joint)]
assert compatible(a0,b0,(.026,.329))
print('reverse fidelity OR',1/ratio(a0,b0))
x=sum(x for x,n in cells)
y=sum(k for k, in report)
z=sum(joint)
print('both, observed alone, reported alone, neither',z,x-z,y-z,420-x-y+z)

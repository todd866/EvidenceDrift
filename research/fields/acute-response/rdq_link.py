"""Sharp relative to Table 1 categorical margins only. Python 3.10+."""
from hashlib import sha256
from itertools import product
from pathlib import Path
from sys import argv
from xml.etree import ElementTree as ET
from urllib.request import urlopen

url = 'https://pmc-oa-opendata.s3.amazonaws.com/PMC5069830.1/PMC5069830.1.xml'
raw = Path(argv[1]).read_bytes() if len(argv)>1 else urlopen(url,timeout=30).read()
assert sha256(raw).hexdigest()=='0bec90e985540d06e51484f9beea00f58dabb11c6bcab60b22f6704ad6a56e10'
rows = [[''.join(c.itertext()).strip() for c in tr]
        for tr in next(ET.fromstring(raw).iter('table-wrap')).iter('tr')]
def counts(i):
    return tuple(int(s.split()[0]) for s in rows[i][1:])
N = counts(34)[1:]
assert N == (521,54)
print('prior treatment column sums',tuple(sum(counts(i)[k] for i in (30,31,32)) for k in (1,2)),N)
assert counts(43)==(571,512,53)
assert [s.split()[0] for s in rows[44][1:]] == ['17.5','12.0','43.4']
print('same-visit upper limit',(512*12.05+53*43.45+6*82)/571)
print('baseline RDQ yes vs no -> later HAMD remission',396/438,121/133)
print('month 6 HAMD remission but RDQ nonremission',50/512)
# Rows and columns each ordered RDQ remitted, nonremitted, missing.
def tables(k):
    r,s,t = (counts(i)[k] for i in (50,51,52))
    x,y,z = (counts(i)[k] for i in (55,56,57))
    assert r+s+t==x+y+z==N[k-1]
    for g in range(t+1):
        for h in range(t-g+1):
            i=t-g-h
            for f in range(z-i+1):
                c=z-i-f
                for e in range(min(s-f,y-h)+1):
                    b=y-h-e
                    d=s-e-f
                    a=x-g-d
                    if min(a,b,d)<0: continue
                    assert a+b+c==r
                    yield (a,b,c,d,e,f,g,h,i)
def scenarios():
    for one,two in product(tables(1),tables(2)):
        a,b,c,d,e,f,g,h,i = (u+v for u,v in zip(one,two))
        yield (e/(d+e)-b/(a+b),e,one,two)
lo,hi = min(scenarios()),max(scenarios())
print('RDQ nonremission risk difference and witnesses',lo,hi)
assert (min(x[1] for x in scenarios()),max(x[1] for x in scenarios()))==(2,62)

# Alert when RDQ >27. Reference positive is six-month HAMD >7.
from fractions import Fraction as F
def ba(tp,fn,fp,tn):
    return (F(tp,tp+fn)+F(tn,tn+fp))/2
for r in (50,55):
    tn,fn=counts(r)[1:]
    fp,tp=counts(r+1)[1:]
    print('alert table',tp,fn,fp,tn,'balanced accuracy',float(ba(tp,fn,fp,tn)),
          'cost limits',F(fp,tp),F(tn,fn))
assert counts(50)[1:]==(396,42) and counts(51)[1:]==(121,12)
assert counts(55)[1:]==(462,9) and counts(56)[1:]==(50,44)
# Restrict both comparisons to the very same people, unknown linkage.
# Per clinician stratum: count paired, alerted early, alerted late.
def paired(k):
    return {(a+b+d+e,d+e,b+e) for a,b,c,d,e,*_ in tables(k)}
gaps=set()
for (n0,f0,f1),(n1,t0,t1) in product(paired(1),paired(2)):
    gaps.add(ba(t1,n1-t1,f1,n0-f1)-ba(t0,n1-t0,f0,n0-f0))
print('same-person balanced accuracy gain',float(min(gaps)),float(max(gaps)))
assert min(gaps)>F(36,100)

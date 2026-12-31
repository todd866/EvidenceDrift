"""Priebe et al., Tables 1 and 3 and p.180. Pass the publisher PDF."""
from fractions import Fraction as F
from itertools import combinations,product
from hashlib import sha256
from pathlib import Path
import subprocess,sys,re

pdf=Path(sys.argv[1])
if sha256(pdf.read_bytes()).hexdigest()!='43c60231585ab5fa2e65815678c0be3ff2b146c6c3aa5dd19572ff5497ed2881':
    raise ValueError('publisher PDF changed')
s=subprocess.check_output(['pdftotext','-raw',str(pdf),'-'],text=True)
t1=s.split('Table 1 Recruitment and follow-up rates')[1].split('Table 2 Baseline')[0]
t3=s.split('Table 3 Patients’ views on whether admission')[1]
names='BG CZ EN DE GR IT LT PL SK ES SE'.split()
def extract(txt,prefix):
    return [list(map(int,l[len(prefix):].split())) for l in txt.splitlines() if l.startswith(prefix)]
eligible,=extract(t1,'Eligible patients, n ')
base,m1,m3=extract(t1,'n ')
n1,n3=extract(t3,'n ')[:2]
p1,p3=extract(t3,'Right, % ')[:2]
for row in (eligible,base,m1,m3,n1,n3):
    assert len(row)==12 and sum(row[:-1])==row[-1]
print('eligible, enrolled, interviews and ratings',*[r[-1] for r in (eligible,base,m1,n1,m3,n3)])
def possible(n,p):
    return [x for x in range(n+1) if 2*abs(100*x-p*n)<=n]

def bounds(n,p):
    vals=[possible(a,b) for a,b in zip(n,p)]
    cases=[row for row in product(*vals[:-1]) if sum(row) in vals[-1]]
    assert cases
    print('compatible above-midpoint totals',min(map(sum,cases)),max(map(sum,cases)))
    return cases

a,b=bounds(n1,p1),bounds(n3,p3)
for label,den in [('ratings',n3),('interviews',m3),('enrolled',base),('eligible',eligible)]:
    fixed=[]
    for i,j in combinations(range(11),2):
        if p3[i]<p3[j]:i,j=j,i
        if all(F(row[i],den[i])>F(row[j]+den[j]-n3[j],den[j]) for row in b):
            fixed.append((names[i],names[j]))
    print(label,len(fixed),fixed if len(fixed)<15 else '')
    for i in [5,10]:
        print(names[i],min(row[i] for row in b)/den[i],max(row[i]+den[i]-n3[i] for row in b)/den[i])
# Within each baseline cohort, place later positives outside earlier negatives first.
# These two directions are disjoint and each bound is attainable by matching.
for direction in [1,-1]:
    def change(u,v):
        return sum(max(0,(v[i]+n1[i]-u[i] if direction==1 else u[i]+n3[i]-v[i])-base[i]) for i in range(11))
    print('minimum observed switches',direction,min(change(u,v) for u,v in product(a,b)))
dist=s.split('point rating scale at 1 month (and 3 months) were:')[1].split('Factors associated')[0]
pairs=re.findall(r'(\d+):\s*(\d+)%\s*\((\d+)%\)',dist)
assert [int(i) for i,_,_ in pairs]==list(range(11))
for j in [1,2]:
    scores=[int(row[j]) for row in pairs]
    print('distribution sum and top six-to-ten',sum(scores),sum(scores[6:]))

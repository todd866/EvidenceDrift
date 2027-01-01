"""Recalculate conditional decisions from Neupane et al. Table 1, no patient data."""
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
from subprocess import check_output
from sys import argv
from xml.etree import ElementTree as E

if not __debug__:raise RuntimeError('Assertions required')
url='https://www.ebi.ac.uk/europepmc/webservices/rest/PMC8412225/fullTextXML'
x=E.fromstring(Path(argv[1]).read_bytes() if len(argv)>1 else check_output(['curl','-fsSL',url]))
s=lambda n:' '.join(''.join(n.itertext()).split())
tables=x.findall('.//table-wrap')
groups=[{},{}]
j=0
for row in tables[0].findall('.//tr'):
 c=[s(z) for z in row]
 if c[0]=='EPDS':j=1
 if not c[0][0].isdigit():continue
 groups[j][int(c[0].strip('a'))]=tuple(int(F(c[k])*100) for k in [4,6,8,10])

assert tables[0].get('id')=='mpr1873-tbl-0001'
assert sha256(repr(groups).encode()).hexdigest()=='ef14dbb282cf774da9c8084435bc2d86c28cd86bc2b060f58e397e2919bb954c'
def frontier(g,i):
    # Exact half-line intersection for each candidate versus every alternative.
    for t in g:
        low,high=F(0),None
        for u in g:
            p=g[t][i]-g[u][i]
            q=9*(g[u][i+1]-g[t][i+1])
            if p>0:low=max(low,F(q,p))
            elif p<0:high=F(q,p) if high is None else min(high,F(q,p))
            elif q>0:high=F(-1)
        if high is None or low<high:yield t,(low,high)
def loss(g,t,i,w):
    return (100-g[t][i])*w+9*(100-g[t][i+1])
for name,g in zip(['PHQ9','EPDS'],groups):
    for i in [0,2]:
        print(name,['reported','all'][i//2])
        # Counts implied for an exact score by adjacent cutoffs, per 100 in each class.
        neg=[(k,g[k][i]-g[k+1][i],g[k+1][i+1]-g[k][i+1]) for k in sorted(g)[:-1]
             if g[k][i]<g[k+1][i] or g[k][i+1]>g[k+1][i+1]]
        print('negative bins (score, cases, noncases)',neg)
        if i==2:assert not neg
        print('strict winners between boundaries',dict(frontier(g,i)))
        for w in (4,9):
            best=min(loss(g,t,i,w) for t in g)
            print(w,[t for t in g if loss(g,t,i,w)==best],best)
phq,epds=groups
assert [phq[k] for k in (10,11)]==[(82,86,83,85),(83,88,76,88)]
assert dict(frontier(phq,0))[11]==(F(63,13),F(45,2))
assert dict(frontier(phq,2))[10]==(F(27,7),F(10))
assert 10 not in dict(frontier(phq,0))
assert [loss(phq,t,i,9) for i in (0,2) for t in (10,11)]==[288,261,288,324]
# Half a percentage point per input can move a two-cutoff contrast by at most w+9.
assert min(288-261,324-288)>9+9
assert epds[16][1]-epds[17][1]==7
# One local monotone repair of the PHQ-9 violation. Equal weights, adjacent pooling.
repaired={k:tuple(v) for k,v in phq.items()}
for k in (10,11):
    repaired[k]=(F(165,2),*phq[k][1:])
assert all(repaired[t][0]>=repaired[t+1][0] for t in range(5,15))
assert [k for k in repaired if loss(repaired,k,0,9)==min(loss(repaired,t,0,9) for t in repaired)]==[11]

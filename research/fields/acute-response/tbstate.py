"""Read the public TBCRC049 source archive in memory. Print aggregates only."""
from hashlib import sha256
from io import BytesIO
from statistics import mean
from urllib.request import urlopen
from xml.etree import ElementTree as ET
from zipfile import ZipFile
from math import comb
from fractions import Fraction as F

base = 'https://pmc-oa-opendata.s3.amazonaws.com/PMC13035468.1/'
with urlopen(base+'43018_2026_1120_MOESM3_ESM.zip',timeout=60) as r:
    data = r.read()
assert sha256(data).hexdigest() == '9320981e935ed05f8f28398d10738a810ba18ea88983542c497df5855efb4861'
archive = ZipFile(BytesIO(data))


def workbook(fig):
    name, = [n for n in archive.namelist() if 'Fig '+fig in n]
    return ZipFile(BytesIO(archive.read(name)))


def cells(book, idx):
    strings = [''.join(e.itertext()) for e in ET.fromstring(book.read('xl/sharedStrings.xml'))]
    root = ET.fromstring(book.read(f'xl/worksheets/sheet{idx}.xml'))
    return {c.get('r'):strings[int(v.text)] if c.get('t')=='s' else v.text
            for c in root.findall('.//{*}c') for v in c.findall('{*}v') if v.text}


from collections import Counter
a=cells(workbook('5A'),1)
b=cells(workbook('5B'),1)
sym='EFGHIJKLMNOPQRSTUVWXYZ'
fun=['A'+c for c in 'CDEFGH']
lasa={(a[c+'2'],a['B'+str(r)]):int(a[c+str(r)]) for c in 'IJKLMNOPQRSTUVWXY' for r in range(3,30) if a.get(c+str(r),'').isdigit()}
md={}
for r in range(2,131):
    v=lambda c:b.get(c+str(r),'')
    key=v('A'),v('B')
    assert key not in md
    md[key]=[v(c) for c in list(sym)+fun+['AA','AI']]

cols='IJKLMNOPQRSTUVWXY'
assert len(md)==129 and len(lasa)==122 and len(md.keys()&lasa.keys())==99
assert {a[c+'2'] for c in cols}=={pid for pid,v in md} and len({a[c+'2'] for c in cols})==17
assert sum(all(x.isdigit() for x in vs) for vs in md.values())==128
for vs in md.values():
    if all(x.isdigit() for x in vs):
        assert all(0<=int(x)<=10 for x in vs[:28])
        assert sum(map(int,vs[:22]))==int(vs[-2])
        assert sum(map(int,vs[22:28]))==int(vs[-1])

def trajectories(include_end=True):
    out={}
    for (pid,visit),values in md.items():
        if not include_end and visit=='End of Study':continue
        if not all(x.isdigit() for x in values):continue
        q=lasa.get((pid,visit))
        if q is None:continue
        out.setdefault(pid,{})[visit]=(-int(values[-2]),-int(values[-1]),q)
    for visits in out.values():
        if 'Cycle 1' not in visits or len(visits)<2:continue
        baseline=visits.pop('Cycle 1')
        yield [tuple(x-y for x,y in zip(row,baseline)) for row in visits.values()]


def overlap(n, a, b, k):
    return F(comb(a,k)*comb(n-a,b-k),comb(n,b)) if 0 <= k <= min(a,b) else F(0)


def triple(n, a, b, c):
    # Condition on the first two sets sharing k slots, then the third missing all k.
    return 1-sum(overlap(n,a,b,k)*overlap(n,k,c,0) for k in range(min(a,b)+1))


def audit(panel, best):
    observed=possible=opposed=0
    probs=[F(1)]
    for vs in panel:
        flags=[]
        for col in zip(*vs):
            flags.append({j for j,x in enumerate(col) if (x==max(col) if best else x>0)})
        possible += all(flags)
        observed += bool(set.intersection(*flags))
        opposed += any(min(r)<0<max(r) for r in vs)
        p=triple(len(vs),*map(len,flags))
        probs=[x*(1-p)+y*p for x,y in zip(probs+[0],[0]+probs)]
    assert sum(probs)==1
    print("best" if best else "improved",len(panel),sum(map(len,panel)),possible,observed,opposed,
          "expected, upper tail",float(sum(j*p for j,p in enumerate(probs))),float(sum(probs[observed:])))


for eos in (True,False):
    panel=list(trajectories(eos))
    for best in (True,False):audit(panel,best)
    print("multiple, pareto counts",sum(len(v)>1 for v in panel),
          sum(sum(not any(all(x>=y for x,y in zip(r,t)) and r!=t for r in vs)
                  for t in set(vs)) for vs in panel))

assert triple(3,1,1,1)==F(1,9) and triple(4,4,1,1)==F(1,4)
labels=Counter(a[c+'1'] for c in cols)
assert Counter(labels.values())=={1:11,2:3}
valid={a[c+'2'] for c in cols if labels[a[c+'1']]==1}
lasa={k:v for k,v in lasa.items() if k[0] in valid}
print("unique display labels only")
for best in (True,False):audit(list(trajectories()),best)

# An independent single-outcome check, without linking the display labels.
z=cells(workbook('5B'),2)
bars=Counter(int(z[c+'5']) for c in 'BCDEFGHIJKLMN')
for include_partial in (True,False):
    changes=[]
    for pid in {p for p,k in md}:
        if (pid,'Cycle 1') not in md:continue
        u=[int(ar[-2]) for (p,k),ar in md.items() if p==pid and k!='Cycle 1'
           and (include_partial or '' not in ar)]
        if u:changes.append(min(u)-int(md[pid,'Cycle 1'][-2]))
    summary=len(changes),sum(changes),sum(bars.elements()),sum((Counter(changes)&bars).values())
    assert summary==(13,-206,-208,12)
    print('symptom rows, total change, chart sum, multiset matches',summary)

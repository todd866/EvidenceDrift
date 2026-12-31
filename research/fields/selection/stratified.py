"""Psychiatric model review supplement and later stratified-care trial."""
from collections import Counter
from fractions import Fraction as F
from pathlib import Path
import sys, re, hashlib
from xml.etree import ElementTree as E
from zipfile import ZipFile

root=Path(sys.argv[1])
def checked(f,h):
    p=root/f
    if hashlib.sha256(p.read_bytes()).hexdigest()!=h:
        raise ValueError(f)
    return p
doc=checked('pred.docx','ce496118d1a823050db3db76ca9eeda9b8e5663cf7c74e816acc8a2ff7742c1c')
with ZipFile(doc) as z:
    tables=E.fromstring(z.read('word/document.xml')).findall('.//{*}tbl')
def read(t):
    return [[''.join(x.text or '' for x in c.findall('.//{*}t')).strip()
             for c in r.findall('./{*}tc')] for r in t.findall('./{*}tr')]
models,ratings=map(read,tables[2:4])
models=[r for r in models[:models.index(['External validation only'])] if r[4]!='Model type']
ratings=[r for r in ratings[:ratings.index(['MODEL VALIDATION ANALYSES'])]
         if r[-1] in ('Low','High','Unclear')]
assert len(models)==len(ratings)==308
types=Counter()
for m,b in zip(models,ratings,strict=True):
    if m[0]:
        ref=re.search(r'\[\d+\]',m[0])[0]
    assert ref in b[0]
    if m[4]=='Predictive':
        types[b[-1],m[-1]!='–']+=1
    if ref=='[92]':
        print(b[0],m[3],m[9:],b[-1])
print('overall',Counter(r[-1] for r in ratings),'Predictive by overall risk and filled external cell',types)
assert sum(types.values())==27

a=E.parse(checked('strat.xml','1f2a5ed3aeadf6dc426be0d2df66df02cb74a4007cf6e8ce9dfcc3dec852afc2'))
ref12=' '.join(''.join(list(a.iter('ref'))[11].itertext()).split())
assert 'Case complexity as a guide' in ref12
t=a.find(".//table-wrap[@id='yoi210070t2']")
r=[[''.join(c.itertext()).strip() for c in tr] for tr in t.iter('tr')]
def counts(j):
    return [tuple(map(int,c.split()[0].split('/'))) for c in r[j][1:3]]
assert r[4][0].startswith('HIT') and 'PHQ-9' in r[10][0]
hit=counts(4)
dep=counts(11)
print('HIT',hit,'PHQ-9',dep)
def limits(h,n,m):
    return max(0,h-(n-m)),min(h,m)
(lo1,hi1),(lo0,hi0)=[limits(h,n,m) for (h,n),(_,m) in zip(hit,dep)]
(y1,n1),(y0,n0)=dep
gap=F(y1,n1)-F(y0,n0)
print('HIT counts in PHQ-9 group',lo1,hi1,lo0,hi0,'outcome gap',float(gap))
slopes=[]
for h1 in range(lo1,hi1+1):
    for h0 in range(lo0,hi0+1):
        u,v=F(h1,n1),F(h0,n0)
        slope=gap/(u-v)
        low=F(y0,n0)-slope*v
        assert 0<=low<=low+slope<=1
        assert low+slope*u==F(y1,n1)
        slopes.append(slope)
        if (h1,h0)==(288,86):
            print('example probabilities',float(low),float(low+slope))
print('count pairs',len(slopes),'required homogeneous effect',float(min(slopes)),float(max(slopes)))

# Condition on published complexity strata, using expected treatment counts.
complex1,complex0=counts(12)
standard1,standard0=counts(13)
assert [tuple(x+y for x,y in zip(c,s)) for c,s in
        [(complex1,standard1),(complex0,standard0)]]==dep
def difference(a,b):
    return F(*a)-F(*b)
dc=difference(complex1,complex0)
ds=difference(standard1,standard0)
nc,mc=complex1[1],complex0[1]
ns,ms=standard1[1],standard0[1]
rc,rs=F(nc,mc),F(ns,ms)
assert rc>rs
extra=nc*dc+ns*ds
print('complex, standard, pooled-standardized differences',float(dc),float(ds),
      float(((nc+mc)*dc+(ns+ms)*ds)/(n1+n0)))
# h1 = extra/d + rc*h0c + rs*h0s >= extra/d + rs*lo0
dmin=extra/(hi1-rs*lo0)
def witness(d,hc,hs):
    c,s=F(hc,mc),F(hs,ms)
    u,v=c+dc/d,s+ds/d
    assert lo0<=hc+hs<=hi0 and lo1<=nc*u+ns*v<=hi1
    for p,q,r,t in [(u,c,complex1,complex0),(v,s,standard1,standard0)]:
        b=F(*t)-q*d
        assert 0<=q<=p<=1 and 0<=b<=b+d<=1 and b+p*d==F(*r)
    print('common uplift',float(d),'expected HIT by stratum',float(nc*u),float(ns*v),hc,hs)
witness(dmin,0,lo0)
witness(F(3,10),30,55)

# Conditional on adherent complex cases actually entering the HIT pathway.
agree=counts(7)[0]
assert agree==(523,583)
floor=nc-(agree[1]-agree[0])
penalty=(rc-rs)*mc
dplus=(extra-penalty*dc)/(hi1-rs*lo0-penalty*F(floor,nc))
hc=mc*(F(floor,nc)-dc/dplus)
assert 0<=hc<=lo0
witness(dplus,hc,lo0-hc)
print('conditional minimum',float(dplus),float(hc))

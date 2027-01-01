"""Screen V2 of doi:10.17632/83rthbp8ys.2, preserving missing and fractional data."""
from collections import defaultdict
from hashlib import sha256
from io import BytesIO
from pathlib import Path
from sys import argv
from urllib.request import urlopen
from zipfile import ZipFile
from openpyxl import load_workbook

if len(argv)>1:
    buf=Path(argv[1]).read_bytes()
else:
    with urlopen('https://data.mendeley.com/public-api/zip/83rthbp8ys/download/2',timeout=60) as res:
        with ZipFile(BytesIO(res.read())) as z:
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


from collections import Counter
from fractions import Fraction as F

def rate(r,j):
    return F(int(r[j]),int(r[3]))

def bounds(r,rule):
    n,b,d=map(int,(r[3],r[4],r[11]))
    left=max(0,b+d-n)
    right=min(b,d)
    if rule=='ordered':
        right=min(right,b*d//n)
    if rule=='analysis':
        right=min(right,int(r[8])-(n-d))
    assert left<=right
    return F(b-right,n),F(b-left,n)

def usable(r):
    return all(type(r[j]) in (int,float) and int(r[j])==r[j] for j in (3,4,11)) and (
        r[5]==0 and r[3]>0 and min(r[4],r[11])>=0 and max(r[4],r[11])<=r[3])

def valid_analysis(r):
    return (type(r[8]) in (int,float) and int(r[8])==r[8] and
        max(r[4],r[3]-r[11])<=r[8]<=r[3])

arms=[r for r in rows.values() if usable(r)]
print('arms, forced overlap, minimum',len(arms),sum(r[4]+r[11]>r[3] for r in arms),
      sum(max(0,r[4]+r[11]-r[3]) for r in arms))
audit=Counter()
cases=[]
for key,g in groups.items():
    rs=[rows[i] for ids in g.values() for i in ids]
    if len(rs)!=2:
        audit['other size']+=1
        continue
    if not all(map(usable,rs)):
        audit['unusable']+=1
        continue
    if len({r[2].lower().split()[0] for r in rs})!=2:
        audit['same drug']+=1
        continue
    a,b=sorted(rs,key=lambda r:rate(r,4),reverse=True)
    if rate(a,4)==rate(b,4):
        audit['tie']+=1
        continue
    category='placebo' if any(r[2].lower()=='placebo' for r in rs) else 'active'
    audit[category]+=1
    cases.append((category,a,b))
print(audit)

def report(cases,rule,label):
    c=Counter()
    for _,a,b in cases:
        x,y=bounds(a,rule)
        z,w=bounds(b,rule)
        c['n']+=1
        c['reversal']+=x<w
        c['either']+=x<w and y>z
        c['strict']+=x>w
        c['tie edge']+=x==w
        c['over5']+=w-x>F(1,20)
        c['both']+=rate(a,11)<rate(b,11)
        c['both flip']+=rate(a,11)<rate(b,11) and x<w
        c['both big']+=rate(a,11)<rate(b,11) and w-x>F(1,20)
    print(label,rule,dict(c))

for cat in ('active','placebo'):
    sub=[r for r in cases if r[0]==cat]
    report(sub,'free',cat)
    report(sub,'ordered',cat)
    report([r for r in sub if all(map(valid_analysis,r[1:]))],'analysis',cat)
    report([r for r in sub if r[1][9]==r[2][9] and r[1][9] and r[1][15]==r[2][15]
            and min(r[1][3],r[2][3])>=100],'ordered','matched '+cat)
    print('examples',cat)
    for _,a,b in sub:
        if rate(a,11)<rate(b,11) and bounds(b,'ordered')[1]-bounds(a,'ordered')[0]>F(1,20) and min(a[3],b[3])>=100:
            print(a[:6],a[8:12],b[2:6],b[8:12])

def close_rates(a,b,limit):
    # Largest possible remaining share in B relative to A at each A overlap.
    # For fixed A, choose the smallest feasible B overlap inside the band.
    n,r,d=map(int,(a[3],a[4],a[11]))
    m,s,e=map(int,(b[3],b[4],b[11]))
    def interval(row):
        l,h=bounds(row,'ordered')
        return int(row[4]-h*row[3]),int(row[4]-l*row[3])
    lo,hi=interval(a)
    low,high=interval(b)
    if not d or not e: return None
    from math import ceil
    gaps=[]
    for i in range(lo,hi+1):
        j=max(low,ceil((F(i,d)-limit)*e))
        if j<=high and abs(F(i,d)-F(j,e))<=limit:
            gaps.append(F(s-j,m)-F(r-i,n))
    return max(gaps,default=None)

for cat in ('active','placebo'):
    for k in (5,10,20):
        scores=[close_rates(a,b,F(k,100)) for typ,a,b in cases
                if typ==cat and rate(a,11)<rate(b,11)]
        print(cat,k,'included',sum(x is not None for x in scores),'can flip',
              sum(x is not None and x>0 for x in scores),'over 5',
              sum(x is not None and x>F(1,20) for x in scores))
_,a,b=next(row for row in cases if 'CL3-20098-063' in str(row[1][0]))
for r in [a,b]:
    print(r[:16])
for k in (10,15,20):
    print(k,close_rates(a,b,F(k,100)))

assert close_rates(a,b,F(15,100))==F(1,820)
assert close_rates(a,b,F(10,100))==-F(1,205)
for typ,u,v in cases:
    if rate(u,11)>=rate(v,11): continue
    p,q=map(lambda r:int(r[11]),(u,v))
    if not p or not q:
        print('no exits',u[0])
        continue
    # Independent full enumeration of the 10-point filter.
    check=max((rate(v,4)-F(j,int(v[3]))-rate(u,4)+F(i,int(u[3]))
        for i in range(p+1) for j in range(q+1)
        if abs(i*q-j*p)*10<=p*q and
        all(r[4]+r[11]<=r[3]+z and z*r[3]<=r[4]*r[11]
            for r,z in ((u,i),(v,j)))),default=None)
    assert check==close_rates(u,v,F(1,10))

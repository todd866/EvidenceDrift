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

from fractions import Fraction as F
from statistics import mean

def arm(rs):
    if any(not isinstance(r[3],(int,float)) for r in rs): return None
    n=sum(r[3] for r in rs)
    assert n>0
    total=low=high=0
    for r in rs:
        t,s=r[11:13]
        if not isinstance(t,(int,float)): return None
        assert 0<=t<=r[3]
        total+=F(str(t))
        if isinstance(s,(int,float)):
            assert 0<=s<=t
            low+=F(str(s))
            high+=F(str(s))
        else:
            high+=F(str(t))
    return total/n,low/n,high/n

def collect():
    for key,g in groups.items():
        rs=[rows[i] for ids in g.values() for i in ids]
        p=[r for r in rs if r[2].lower().strip()=='placebo']
        if not p: continue
        a=[r for r in rs if r not in p]
        assert len(p)==1 and a
        x,y=arm(a),arm(p)
        if not x or not y:
            print('missing total',key)
            continue
        yield (x[0]-y[0],x[1]-y[2],x[2]-y[1],len(a),type(p[0][1])==int,
               all(isinstance(r[12],(int,float)) for r in rs),key)

def report(label,rs):
    known=[r for r in rs if r[5]]
    print(label,len(rs),len(known))
    for cut in (0,F(2,100),F(5,100)):
        fav=[r for r in rs if r[0]<-cut]
        print(float(cut),len(fav),sum(r[1]>cut for r in fav),sum(r[2]>cut for r in fav),
              sum(r[5] for r in fav),sum(r[5] and r[1]>cut for r in fav))
    print('mean total,side,remaining',*[round(float(100*mean(v)),3) for v in
          zip(*[(t,s,t-s) for t,s,*_ in known])])
    print('reverse',sum(t>0 and s<0 for t,s,*_ in known))

trials=list(collect())
report('all',trials)
report('two arms',[r for r in trials if r[3]==1])
report('dated',[r for r in trials if r[4]])
report('unpublished',[r for r in trials if not r[4]])

for name in ('fluoxetine','agomelatine'):
    matched=[]
    for key,g in groups.items():
        rs=[rows[i] for ids in g.values() for i in ids]
        a=[r for r in rs if r[2].lower().split()[0]==name]
        p=[r for r in rs if r[2].lower().strip()=='placebo']
        if not a or not p: continue
        x,y=arm(a),arm(p)
        if x and y and all(isinstance(r[12],(int,float)) for r in a+p):
            matched.append((x[0]-y[0],x[1]-y[1]))
    print(name,len(matched),*[round(float(mean(v)*100),3) for v in zip(*matched)],
          sum(t<0 and s>0 for t,s in matched))

assert len(groups)==522 and len(rows)==1199
assert sum(any(k.lower().strip()=='placebo' for k in g) for g in groups.values())==304
assert len(trials)==265 and sum(r[5] for r in trials)==247
assert sum(t<0 and s>0 and known for t,s,_,_,_,known,_ in trials)==88
for t,s,u,_,_,known,key in trials:
    print(key,'total',str(t),'side interval',str(s),str(u),'complete',known)

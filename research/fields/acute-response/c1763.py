"""Screen V2 of doi:10.17632/83rthbp8ys.2, preserving missing and fractional data."""
from collections import defaultdict
from hashlib import sha256
from io import BytesIO
from pathlib import Path
from sys import argv
from subprocess import check_output
from zipfile import ZipFile
from openpyxl import load_workbook

if len(argv)>1:
    buf=Path(argv[1]).read_bytes()
else:
    data=check_output(['curl','-fsSL','https://data.mendeley.com/public-api/zip/83rthbp8ys/download/2'])
    with ZipFile(BytesIO(data)) as z:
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


from math import log,sqrt,exp
import pymupdf
import re

def document(name,digest):
    urls={'app.pdf':'https://rcastoragev2.blob.core.windows.net/8ad9d9b084fd047cabeced50bc3d49f9/mmc1.pdf',
          'mir.pdf':'https://www.iqwig.de/download/a05-20c_abschlussbericht_1-1_bupropion_mirtazapin_und_reboxetin_bei_depressionen.pdf'}
    data=(Path(argv[2])/name).read_bytes() if len(argv)>2 else check_output(['curl','-fsSL',urls[name]])
    assert sha256(data).hexdigest()==digest
    return pymupdf.open(stream=data,filetype='pdf')

def page(d,n):
    return ' '.join(d[n-1].get_text().split())

app=document('app.pdf','82558eda4410aabb1547556278e321a80866955497a22a1a887b3ec3a12b127b')
iq=document('mir.pdf','10c2ddd8367cf5a071854898bb3e68704f1651b96cbe7ae47a6f883c720f9911')
assert 'Benkert 2006(C-1763)' in page(app,11)
assert '452. Szegedi 2006' in page(app,58)
for t in (page(app,58),page(iq,523)):
    assert 'Benkert O, Szegedi A, Philipp M' in t
    assert 'Mirtazapine orally disintegrating tablets versus venlafaxine' in t
assert 'C-1763 MIR vs. VEN 275 Benkert 2006' in page(iq,120)
assert 'C-1763 Mirtazapin Venlafaxin 140 135' in page(iq,159)
assert 'C-1763 Mirtazapin Venlafaxin p-Wert 130 128' in page(iq,374)
assert '127 115 70 (55,1) 56 (48,7)' in page(iq,314)
target=[sorted(sum(g.values(),[])) for g in groups.values()
        if {'mirtazapine','venlafaxine'}<={s.lower().split()[0] for s in g}]
assert target==[[620,621],[640,641]]
for i in (620,621):
    assert all(rows[i][j]==rows[i+20][j] for j in (2,8,11,12,13,14,15))
print('IDs',len(groups),'numeric N',sum(r[3] for r in rows.values() if isinstance(r[3],(int,float))))
def effect(pair,k):
    a,b=[rows[i] for i in pair]
    x,y=a[k],b[k]
    n,m=a[3],b[3]
    return log(y*(n-x)/(x*(m-y))),1/x+1/(n-x)+1/y+1/(m-y)

def replay(k,number):
    line=page(app,number)
    m=re.search(r'mirt venl\s*(-?\.\d+)\s+(\.\d+)',line)
    obs,se=map(float,m.groups())
    (a,v),(b,w)=[effect(pair,k) for pair in target]
    # Fit one common added variance to the printed SE alone.
    left,right=0.,1.
    for _ in range(80):
        mid=(left+right)/2
        if 1/(v+mid)+1/(w+mid)>1/se**2: left=mid
        else: right=mid
    fitted=(a/(v+mid)+b/(w+mid))*se**2
    assert abs(fitted-obs)<1e-6 and se<min(sqrt(v),sqrt(w))
    print(number,k,obs,se,'single',round(a,5),round(b,5),'SE',round(sqrt(v),5),round(sqrt(w),5),
          'tau2',round(mid,6),'prediction',round(fitted,8),'error',round(fitted-obs,8))
for j,p,q in [(4,162,212),(11,166,215),(6,175,221),(12,179,225)]:
    for n in (p,q): replay(j,n)

from collections import Counter

signatures=defaultdict(list)
for key,g in groups.items():
    ids=sum(g.values(),[])
    if len(ids)!=2: continue
    def sig(i):
        r=rows[i]
        return (r[2].split()[0].lower(),r[11],r[12],r[14],r[15])
    if all(type(x) in (int,float) for i in ids for x in sig(i)[1:]):
        signatures[tuple(sorted(map(sig,ids)))].append(key)
print('complete pairs',sum(map(len,signatures.values())),[v for v in signatures.values() if len(v)>1])

# Table 24. Distinguish publication matches from protocol labels.
t=' '.join(page(iq,i) for i in [112,113])
print('exclusions',t.count('Kein Einschluss'),Counter(re.findall(r'Kein Einschluss \(([^)]+)\)',t)))
for i,protocol,sheet,anchor in [
    (578,'84062',43,'84062'),(592,'85031',60,'Van Moffaert 1995b'),
    (596,'85042',45,'Mullin 1996'),(598,'85146',63,'85146'),
    (600,'E-1527',62,'Wheatley 1998'),(602,'E-1562',38,'Leinonen 1999'),
    (618,'E-1620',61,'Versiani 2005')]:
    assert 'Kein Einschluss' in t.split(protocol+' ',1)[1][:115]
    assert anchor in page(app,sheet),(anchor,sheet)
    print(protocol,i,rows[i][0])

assert '2009-011795-29' in page(app,15) and 'Heun 2013' in page(app,29)
for i in [41,42]:
    assert all(rows[i][k]==rows[i+13][k] for k in [2,3,4,6,8,11,12,14,15])

def direct(a,b,k,omit):
    top=bottom=0
    parts=[]
    for g in groups.values():
        ids=sum(g.values(),[])
        if any(i in omit for i in ids): continue
        def count(s):
            part=[rows[i] for i in ids if rows[i][2].lower().split()[0]==s]
            if not part or any(type(r[k]) not in (float,int) for r in part): return 0,0
            return sum(r[k] for r in part),sum(r[3] for r in part)
        x,n=count(a)
        y,m=count(b)
        if not n or not m: continue
        top+=x*(m-y)/(n+m)
        bottom+=y*(n-x)/(n+m)
        parts.append((x,n,y,m))
    return len(parts),top/bottom if parts else None

for b in ['placebo','amitriptyline','fluoxetine','trazodone','citalopram']:
    print(b,[direct('mirtazapine',b,4,omit) for omit in [[],[578,592,596,600,602,618],[578,592,596,598,600,602,618]]])
for k in (4,11,6,12):
    print('agomelatine',k,[direct('agomelatine','placebo',k,omit) for omit in [[],[54]]])
    for ids in target:
        mu,var=effect(ids,k)
        print(ids[0],k,round(exp(mu),4),round(exp(mu-1.96*sqrt(var)),4),round(exp(mu+1.96*sqrt(var)),4))

def external(k,n):
    t=page(app,n)
    m=re.search(r'mirt sert\s*(-?[0-9]*\.\d+)\s+(\.\d+)',t)
    assert m
    control,control_se=map(float,m.groups())
    mu,v=effect([610,611],k)
    tau=control_se**2-v
    a,b=zip(*(effect(pair,k) for pair in target))
    weights=[1/(x+tau) for x in b]
    pred=sum(x*y for x,y in zip(a,weights))/sum(weights)
    se=1/sqrt(sum(weights))
    true,err=map(float,re.search(r'mirt venl\s*(-?\.\d+)\s+(\.\d+)',t).groups())
    assert abs(mu-control)<1e-5 and abs(pred-true)<.000025 and abs(se-err)<.015
    print(n,'control diff, tau2, coef diff, SE diff',*(round(z,8) for z in [mu-control,tau,pred-true,se-err]))
for k,p,q in [(4,162,212),(11,166,215),(6,175,221),(12,179,225)]:
    for n in (p,q): external(k,n)

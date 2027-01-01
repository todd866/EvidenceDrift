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

from math import exp,log,sqrt,erfc
from urllib.request import urlopen
import pymupdf
url='https://www.nice.org.uk/guidance/ng222/evidence/a-service-delivery-pdf-11131004414'
pdf=Path(argv[2]).read_bytes() if len(argv)>2 else urlopen(url,timeout=45).read()
assert sha256(pdf).hexdigest()=='019fc909860d098ae5784a76214416ac88b6cc591951a0b53623c606d8396ec1'
doc=pymupdf.open(stream=pdf,filetype='pdf')
for page,fig in [(236,58),(246,76)]:
    assert f'Figure {fig}: Response' in ' '.join(doc[page-1].get_text().split())

# Manual transcription from Figure 58. SSRI events, N, TCA events, N.
primary=[(46,71,48,73),(35,58,18,32),(27,51,27,55),(32,70,30,68),(201,380,45,92)]
secondary=[
(28,65,35,71),(16,20,17,20),(14,32,14,34),(12,20,11,20),(84,161,40,80),
(16,32,18,33),(22,35,17,31),(42,103,41,102),(9,20,7,20),(14,27,14,28),
(18,44,18,47),(26,57,22,49),(12,20,16,22),(31,63,37,65),(40,67,51,75),
(22,32,12,30),(53,112,59,110),(32,81,40,79),(7,21,6,21),(17,34,21,32),
(19,40,23,40),(18,51,22,51),(77,149,86,149),(7,21,9,19),(77,185,85,186)]
# Figure 76 includes the primary rows,
# omits Chiu, GSK and Keegan and adds Moller 2000.
inpatient=[secondary[i] for i in [10,16,17,23]]
outpatient=primary+[r for i,r in enumerate(secondary) if i not in (3,10,11,12,16,17,23)]+[(51,116,71,124)]
def totals(g):return tuple(map(sum,zip(*g)))
print('totals',*[totals(g) for g in [primary,secondary,inpatient,outpatient]])
def fit(g):
    x=w=0
    for a,n,b,m in g:
        z=1/(1/a-1/n+1/b-1/m)
        x+=z*log(a*m/(b*n))
        w+=z
    return x/w,1/sqrt(w)
def show(g):
    x,s=fit(g)
    return [round(v,6) for v in (exp(x),exp(x-1.96*s),exp(x+1.96*s),erfc(abs(x/s)/sqrt(2)))]
for g in [primary,secondary,inpatient,outpatient,primary+secondary,inpatient+outpatient]:print(show(g))
def swap(g,idx):
    alt=g.copy()
    for j,i in [(6,449),(8,419),(14,451)]:
        if j not in idx:continue
        a,b=sorted([rows[i],rows[i+1]],key=lambda r:r[2],reverse=True)
        assert (a[2],b[2])==('fluoxetine','amitriptyline')
        assert (a[3],b[3])==secondary[j][1::2]
        alt[alt.index(secondary[j])]=(a[4],a[3],b[4],b[3])
    return alt
def subgroup(g,h):
    x,s=fit(g)
    y,t=fit(h)
    return round(erfc(abs(x-y)/sqrt(2*(s*s+t*t))),6)
from itertools import combinations
for n in range(4):
    for ids in combinations([6,8,14],n):
        s=swap(secondary,ids)
        o=swap(outpatient,ids)
        print(ids,show(s),subgroup(primary,s),show(o),subgroup(inpatient,o))

assert [totals(g) for g in [primary,secondary,inpatient,outpatient]]==[(341,630,168,320),(713,1492,721,1414),(110,258,126,255),(945,1883,785,1512)]
for j,i in [(5,407),(12,433),(18,453)]:
    assert secondary[j]==tuple(rows[a][b] for a in [i,i+1] for b in [4,3])
def compatible(n,p):
    return [x for x in range(n+1) if abs(100*x/n-p)<.05]
for n,r,rem,comp in [(65,46.7,18.3,87.7),(71,66,28.3,66.2)]:
    print('compatible',[(m,x,y) for m in range(compatible(n,comp)[0],n+1) for x in compatible(m,r) for y in compatible(m,rem)])
assert secondary[0]==(28,65,35,71)
assert round(show(secondary)[3],2)==.06 and round(subgroup(primary,secondary),2)==.14
assert round(show(outpatient)[3],2)==.18 and round(subgroup(inpatient,outpatient),2)==.31
for g,h in [(primary,secondary),(inpatient,outpatient)]:
    for n in range(4):
        for ids in combinations([6,8,14],n):
            assert subgroup(g,swap(h,ids))>.05

"""Crosswalk NICE escitalopram tables. Optional local inputs B1, Appendix 19c, PMDA."""
from hashlib import sha256
from io import BytesIO
from math import sqrt
from pathlib import Path
from subprocess import check_output
from sys import argv
import re
import pymupdf
from openpyxl import load_workbook

def get(i,url,digest):
    raw=Path(argv[i]).read_bytes() if len(argv)>i else check_output(['curl','-fsSL',url])
    assert sha256(raw).hexdigest()==digest
    return raw
root='https://www.nice.org.uk/guidance/ng222/evidence/'
buf=get(1,root+'b1-clinical-evidence-tables-for-review-questions-2.12.2-excel-400716158871',
        '906f4bab77b5a35406733a6307156d436d04381c0b78c2f8b4759fe3b41bb892')
b=list(load_workbook(BytesIO(buf),read_only=True,data_only=True)['Primary endpoint outcomes'].values)
d=pymupdf.open(stream=get(2,root+'full-guidance-appendix-19c-pdf-8777998552',
    '53a118c22751df167b08950e9388bc76f7488286d1379d8a138d1f35250cbcf5'),filetype='pdf')
get(3,'https://www.pmda.go.jp/drugs/2011/P201100076/79000500_22300AMX00517_K136_1.pdf','7b047d8654ed39a364068db4dbe9e67c251f52290cb3e748933836e08198804a')
def page(j):
    return ' '.join(d[j-1].get_text().split())
# Manual identity map in source order. None means no aligned B1 comparison.
cross={144:[466,311,194,78,88,369,642,198,196,109,108],
       151:[466,311,194,88,439,369,635,44,116,197,67,198,None,400,None,333,643,79,665,442]}
matched=[]
links=[]
for j,ids in cross.items():
    text=page(j).split('Order ')[1].split('Subtotal')[0]
    events=re.findall(r'(\d+)/(\d+) (\d+)/(\d+)',text)
    assert len(events)==len(ids)
    for pos,(row,counts) in enumerate(zip(ids,events),1):
        if row is None:continue
        r=b[row-1]
        arms=[k for k in range(0,r[5]*34,34) if (r[k+6]=='Pill placebo')==(j==144) or r[k+6]=='Escitalopram']
        arms.sort(key=lambda k:r[k+6]!='Escitalopram')
        if len(arms)!=2:continue
        x,y=arms
        a,n,c,m=map(int,counts)
        if (r[x+38],r[y+38])!=(n,m):continue
        old=(n-a,m-c)
        new=(r[x+16],r[y+16])
        print(j,pos,row,r[0],r[y+6],old,new)
        links.append((j,row,new))
        matched.append((row,old,new))
print('contrasts, unique rows, identical, changed rows',len(matched),len(set(i for i,_,_ in matched)),
      sum(o==v for _,o,v in matched),sorted(set(i for i,o,v in matched if o!=v)))
for j in (154,171,185,198):
    assert 'KHAN2007B dlx 136 -18.00(94.00) 126 -15.90(10.30)' in page(j)
pattern=r'(\d+) (-?\d+\.\d+)\((\d+\.\d+)\) (\d+) (-?\d+\.\d+)\((\d+\.\d+)\)'
rows=[list(map(float,v)) for v in re.findall(pattern,page(154).split('Subtotal')[0])]
assert len(rows)==19 and sum(r[0] for r in rows)==2586 and sum(r[3] for r in rows)==2572
assert rows[15][2]==94
def fit(sub,random):
    effects=[]
    for n,x,s,m,y,t in sub:
        df=n+m-2
        g=(1-3/(4*df-1))*(x-y)/sqrt(((n-1)*s*s+(m-1)*t*t)/df)
        effects.append((g,1/n+1/m+g*g/(2*(n+m))))
    def average(tau):
        w=[1/(v+tau) for _,v in effects]
        return sum(i*g for i,(g,_) in zip(w,effects))/sum(w),w
    z,w=average(0)
    q=sum(i*(g-z)**2 for i,(g,_) in zip(w,effects))
    tau=max(0,(q-len(w)+1)/(sum(w)-sum(i*i for i in w)/sum(w)))
    z,w=average(tau if random else 0)
    h=1.96/sqrt(sum(w))
    return [round(v,4) for v in (z,z-h,z+h,q)]
print('sample SD ceiling',60*sqrt(136/135))
for sd in (94,9.4,.75*sqrt(136),.85*sqrt(136)):
    rows[15][2]=sd
    print(sd,fit([rows[15],rows[0]],True),fit(rows,False))
# Screen both arms together. The four plots contain extra studies, so even
# unrelated matches are included as candidates rather than silently excluded.
for origin,plots in [(144,(146,147)),(151,(153,154))]:
    sizes=set()
    for j in plots:
        parsed=re.findall(pattern,page(j))
        assert parsed
        sizes.update((int(x[0]),int(x[3])) for x in parsed)
    pairs=[(row,new) for src,row,new in links if src==origin]
    print('continuous pairs',origin,len(sizes),'hits',[(i,v) for i,v in pairs if v in sizes])
assert [round(x,2) for x in fit(rows,False)][:1]==[-.08]
rows[15][2]=94
assert [round(x,2) for x in fit(rows,False)]==[-.07,-.12,-.02,24.22]
assert [round(x,2) for x in fit([rows[15],rows[0]],True)]==[.03,-.11,.17,.34]
for j,section in [(127,'03 Escitalopram'),(168,'01 SNRI Duloxetine')]:
    chunk=page(j).split(section)[1].split('Subtotal')[0]
    pairs=[tuple(map(int,t)) for t in re.findall(r'(\d+)/(\d+) (\d+)/(\d+)',chunk)]
    assert len(pairs)==3
    if j==127:pairs=[(c,m,a,n) for a,n,c,m in pairs]
    print(j,'response complements',[(n-a,n,m-c,m) for a,n,c,m in pairs])
occurrences=[(j,v) for j in range(144,199) for v in re.findall(pattern,page(j))]
print('parsed pairs, max SD except 94',len(occurrences),
      max(float(v[k]) for _,v in occurrences for k in (2,5) if float(v[k])!=94))
assert [j for j,v in occurrences for k in (2,5) if float(v[k])==94]==[154,171,185,198]

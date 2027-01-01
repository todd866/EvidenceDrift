"""NICE B1, B3, review B, Cipriani V2 zip. Optional positional local paths in that order."""
from hashlib import sha256
from pathlib import Path
from sys import argv
from subprocess import check_output
from io import BytesIO
from zipfile import ZipFile
from openpyxl import load_workbook
from collections import Counter
import pymupdf

if not __debug__:raise RuntimeError('Verification needs assertions')
def get(i,url,digest):
    b=Path(argv[i]).read_bytes() if len(argv)>i else check_output(['curl','-fsSL',url])
    if i==4:
        with ZipFile(BytesIO(b)) as z:
            k,=[k for k in z.namelist() if k.endswith('.xlsx')]
            b=z.read(k)
    assert sha256(b).hexdigest()==digest
    return b
base='https://www.nice.org.uk/guidance/ng222/evidence/'
b1=get(1,base+'b1-clinical-evidence-tables-for-review-questions-2.12.2-excel-400716158871',
       '906f4bab77b5a35406733a6307156d436d04381c0b78c2f8b4759fe3b41bb892')
b3=get(2,base+'b3-forest-plots-for-firstline-treatment-of-more-severe-depression-pdf-400716158873',
       '002dda1bdf45ad41db7e44948cc39643b5ed1f8d8fb655965db3448781b326ac')
review=get(3,base+'b-treatment-of-a-new-episode-of-depression-pdf-11131004415',
           'fa6e79e6cd27d9f854745ff1f11d2bd23cde0919c1eea2b1ddfc239a30c469c3')
cip=get(4,'https://data.mendeley.com/public-api/zip/83rthbp8ys/download/2',
        '16743cadb138a9fe35561c49c6c32aee382d236a49ae5063cce5385707c00afc')
pdf=pymupdf.open(stream=b3,filetype='pdf')
for page,figure in [(121,400),(123,402),(124,403),(126,405)]:
    assert 'Figure '+str(figure) in ' '.join(pdf[page-1].get_text().split())
assert 'HOMDEP-MENOP' in pymupdf.open(stream=review,filetype='pdf')[197].get_text()
w=load_workbook(BytesIO(b1),read_only=True,data_only=True)
rows=list(w['Primary endpoint outcomes'].values)
def num(x):return type(x) in (int,float) and int(x)==x and x>=0
def arms(r):return [r[k:k+34] for k in range(6,6+34*r[5],34)]
assert all(r[5] in range(2,6) for r in rows[4:680])
from collections import defaultdict
sig=defaultdict(list)
count=Counter()
for j,r in enumerate(rows[4:680],5):
    aa=arms(r)
    count['arms']+=len(aa)
    if all(num(x[32]) and num(x[3]) for x in aa):
        count['records']+=1
        sig[tuple(sorted((x[0],x[32],x[3]) for x in aa))].append((j,r[0]))
    valid=[x for x in aa if num(x[33]) and any(num(x[k]) for k in (6,10))]
    flags=[x for x in valid if any(num(x[k]) and x[k]>x[33] for k in (6,10))]
    count.update(eligible=len(valid),flagged=len(flags),tested=bool(valid),flag=bool(flags))
print(count)
for k,v in sig.items():
    if len(v)>1:print(v,k)
assert count==Counter(arms=1541,eligible=852,records=562,tested=368,flagged=24,flag=17)
assert sorted([j for j,_ in v] for v in sig.values() if len(v)>1)==[[197,326],[220,553],[595,652]]
assert any(r[:2]==('Forest Research Institute 2004a','SCT-MD-16') for r in w['Study characteristics'].values)
ids={r[0] for r in load_workbook(BytesIO(cip),read_only=True,data_only=True)['DATA'].values}
assert {'Kennedy2005 (SCT-MD-16)','Schoene1993 (Geretsegger1994 MY1021/BRC)'}<=ids
assert rows[394][0]=='Macias-Cortes 2015'
assert [(x[32],x[3],x[6],x[10],x[20],x[21]) for x in arms(rows[394])]==[(46,7,7,19,11.7,3.7),(43,6,2,5,15,3.7)]
for j in (595,652):
    assert [(x[32],x[3]) for x in arms(rows[j-1])]==[(100,38),(103,41),(105,58),(48,21)]
# Manual transcription in plotted order. Q around MH for log risk ratios.
from math import log,exp,sqrt,erfc
# Figure 400. Arm mean, SD and n, intervention first. Fluoxetine rows 10-21.
scores=[
(12.3,7.52,115,13.1,7.52,128),(15.6,10.04,280,18.2,10.06,281),(13.1,10,60,17.5,8.5,32),
(13.1,6.6,98,17.1,6.9,106),(17.2,10.89,143,20.5,10.69,151),(19.8,7.8,21,20,4.3,21),
(9.32,7.15,197,9.3,6.6,100),(20.2,4.56,17,22.3,4.95,15),(14.3,9.1,188,16.7,9.1,189),
(12.3,7.08,179,13.2,7.73,59),(14.9,8.4,54,15.5,6.7,55),(12.8,7.7,20,19.7,6.5,16),
(13.3,7.6,133,15.9,8.6,147),(12.5,7.4,146,13.4,8.4,158),(13.3,7.3,47,12.6,6.4,43),
(13.5,8.25,12,12.09,8.23,11),(6,8.59,10,14,8.59,10),(11.7,3.7,46,15,3.7,43),
(14.2,4.14,103,14.8,4.02,97),(18.09,8.89,99,18.4,9.2,95),(14,7.7,326,15.7,7.4,329),
(14,7.53,163,17.3,7.92,158),(12.2,8.1,137,13.8,8,137),(13.09,8.37,144,15.34,8.87,136),
(13.7,5.61,19,15.6,5.61,10),(13.3,7.8,104,13.6,8,103),(11.5,5.8,55,13.9,6.4,50),
(15.61,10.38,243,17.5,10.86,125),(15.8,10.35,360,18.3,10.1,124),
(13.1,6.94,214,13.8,7.5,105),(12.6,10.12,109,12.2,9,19)]
# Fluoxetine only, Figures 402,403,405. Events and n, intervention first.
rem=[(57,127,34,128),(15,57,4,58),(25,137,24,149),(30,148,38,158),(58,154,46,152),
(14,47,9,43),(10,33,22,70),(3,13,3,11),(6,31,9,30),(7,46,2,43),(28,104,22,102),
(23,103,17,98),(15,99,14,95),(11,37,21,75),(71,336,44,335),(55,155,51,154)]
resp=[(72,127,43,128),(20,57,21,58),(14,32,4,29),(77,137,69,149),(89,148,91,158),
(83,154,73,152),(17,35,9,35),(17,33,33,70),(6,14,6,14),(6,13,6,11),(9,31,10,30),
(19,46,5,43),(45,104,37,102),(52,103,41,98),(27,99,23,95),(77,185,39,169),
(15,37,28,75),(121,336,90,335),(88,155,78,154),(112,308,9,48),(89,189,18,78)]
disc=[(42,210,21,72),(30,127,52,128),(9,57,6,58),(12,32,13,29),(19,137,40,149),
(17,148,21,158),(57,154,50,152),(5,35,12,35),(11,22,12,26),(23,47,22,43),
(12,33,24,70),(1,13,0,11),(4,31,6,30),(7,46,6,43),(18,104,24,102),(35,103,26,98),
(32,99,40,95),(12,72,9,72),(87,185,95,169),(137,308,21,48),(14,37,31,75),
(72,336,65,335),(59,155,53,154),(137,308,21,48),(73,189,36,78)]
def pool(rows):
    binary=len(rows[0])==4
    pairs=[]
    if binary:
        corrected=[(a+.5,n+1,b+.5,m+1) if not a*b else (a,n,b,m) for a,n,b,m in rows]
        fixed=log(sum(a*m/(n+m) for a,n,b,m in corrected)/sum(b*n/(n+m) for a,n,b,m in corrected))
        pairs=[(log(a*m/(b*n)),1/a+1/b-1/n-1/m) for a,n,b,m in corrected]
    else:
        for a,s,n,b,t,m in rows:
            k=n+m-2
            g=(a-b)*(1-3/(4*k-1))/sqrt(((n-1)*s*s+(m-1)*t*t)/k)
            pairs.append((g,1/n+1/m+g*g/(2*(n+m-3.94))))
        fixed=sum(y/v for y,v in pairs)/sum(1/v for y,v in pairs)
    q=sum((y-fixed)**2/v for y,v in pairs)
    w=sum(1/v for y,v in pairs)
    tau=max(0,(q-len(rows)+1)/(w-sum(1/v**2 for y,v in pairs)/w))
    W=sum(1/(v+tau) for y,v in pairs)
    y=sum(y/(v+tau) for y,v in pairs)/W
    z=y*sqrt(W)
    return [round(exp(x) if binary else x,5) for x in (y,y-1.96/sqrt(W),y+1.96/sqrt(W))]+[round(x,5) for x in (q,z,erfc(abs(z)/sqrt(2)))]
assert disc[19]==disc[23]==(137,308,21,48)
for a,i,totals,expected in [
    (scores,17,(3842,3053),(-.23,-.29,-.16,44.43)),
    (scores[9:21],8,(1175,1063),(-.22,-.35,-.08,22.44)),
    (rem,9,(428,1627,360,1701),(1.24,1.07,1.43,19.18)),
    (resp,11,(1055,2343,733,2031),(1.29,1.15,1.44,37.65)),
    (disc,13,(925,2988,706,2278),(.91,.82,1.,29.10))]:
    sums=tuple(sum(c) for c in zip(*a))
    assert (sums if len(sums)==4 else sums[2::3])==totals
    assert tuple(round(x,2) for x in pool(a)[:4])==expected
    assert a[i][-1]==43 and a[i][len(a[i])//2-1]==46
    print(len(a),'estimate low high Q z p',pool(a),'without HOMDEP',pool(a[:i]+a[i+1:]))
print('one matching row removed',pool(disc[:19]+disc[20:]))
print('both changes',pool([x for i,x in enumerate(disc) if i not in (13,19)]))
print('leave-one-out p >= .05',sum(pool(disc[:i]+disc[i+1:])[-1]>=.05 for i in range(len(disc))))

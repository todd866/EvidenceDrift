"""NICE NG222 Versiani audit. Optional local inputs B1, B3, 17c, 19c, B4."""
from contextlib import redirect_stdout
from io import StringIO, BytesIO
from math import exp,log,sqrt
from pathlib import Path
from subprocess import check_output
from sys import argv
from hashlib import sha256
import pymupdf
from openpyxl import load_workbook

with redirect_stdout(StringIO()):
    from b1joint import studies, pool, b, data

def get(i,name,digest):
    url='https://www.nice.org.uk/guidance/ng222/evidence/'+name
    raw=Path(argv[i]).read_bytes() if len(argv)>i else check_output(['curl','-fsSL',url])
    assert sha256(raw).hexdigest()==digest
    return raw
def read(doc,j):
    return ' '.join(doc[j-1].get_text().split())
a=pymupdf.open(stream=get(3,'full-guidance-appendix-17c-pdf-243833301',
    '86ba0ea817c8f75e5cbdedffc3c0edac7d4c9510698047ccb89958c6cd0ffddb'),filetype='pdf')
d=pymupdf.open(stream=get(4,'full-guidance-appendix-19c-pdf-8777998552',
    '53a118c22751df167b08950e9388bc76f7488286d1379d8a138d1f35250cbcf5'),filetype='pdf')
b4=get(5,'b4-pairwise-and-nma-comparisons-for-review-questions-2.12.2-excel-400716158874',
       'e6db4f27dd5ebd54e5fa7339d517df31efae44f65266ce536d50391063c483c3')
def sheet(buf,title):
    return load_workbook(BytesIO(buf),read_only=True,data_only=True)[title].values
trial,=[r for r in sheet(data,'Study characteristics') if r[0]=='Versiani 1989']
assert trial[3]=='2004 GL' and trial[19]==326
title='A double-blind comparative trial of moclobemide v. imipramine and placebo in major depressive episodes'
assert title in trial[65] and title in read(a,72)
entry=read(a,54).split('VERSIANI1989')[1].split('VERSIANI1990')[0]
assert 'Non-response 50% reduction in HRSD' in entry and 'Imipramine (164) + Placebo (162)' in entry
assert '26 (5.4) 25.5 (5.1) 25.4 (5.0)' in entry
assert tuple(b[636][i] for i in (20,21,54,55))==(25.5,5.1,25.4,5)
for j,label,line in [
 (263,'Mean endpoint scores','158 -13.49(8.79) 152 -14.31(8.26)'),
 (265,'Non-responders','64/164 63/164'),
 (299,'Mean endpoint scores','158 -13.49(8.79) 157 -7.24(8.51)'),
 (299,'Non-responders','64/164 116/162')]:
    section=read(d,j).split(label,1)[1].split('Outcome:')[0]
    assert 'Versiani1989A Y O I '+line in section
    if j!=299:assert 'Imipramine' in section.split('Versiani1989A')[0]
assert studies[-1]==(152,164,157,162)
alternate=(164-63,164,162-116,162)
# Remaining Figure 437 subgroups by printed order, excluding imipramine.
others=[(31,55,15,54),(34,59,20,56),(29,50,17,50),(6,19,6,22),(27,60,27,62),
        (10,13,6,15),(14,43,5,43),(31,50,21,50),(86,149,49,150),(24,50,12,50),
        (85,120,65,189),(7,18,1,12),(53,94,9,45)]
assert list(map(sum,zip(*(others+studies))))==[1241,2264,854,2187]
pair=list(sheet(b4,'More severe'))[94]
assert pair[:4]==('TCAs','Placebo','Response (ITT)','2.05 [1.66, 2.53]')
def odds(rows):
    y=[log(x*(m-z)/(z*(n-x))) for x,n,z,m in rows]
    v=[1/x+1/(n-x)+1/z+1/(m-z) for x,n,z,m in rows]
    w=[1/r for r in v]
    center=log(sum(x*(m-z)/(n+m) for x,n,z,m in rows)/sum(z*(n-x)/(n+m) for x,n,z,m in rows))
    q=sum(i*(j-center)**2 for i,j in zip(w,y))
    tau=max(0,(q-len(rows)+1)/(sum(w)-sum(i*i for i in w)/sum(w)))
    wt=[1/(r+tau) for r in v]
    mu=sum(i*j for i,j in zip(wt,y))/sum(wt)
    return [exp(mu+k/sqrt(sum(wt))) for k in (0,-1.96,1.96)]
for label,last in [('published',studies[-1:]),('omit',[]),('alternate',[alternate])]:
    sub=studies[:-1]+last
    allrows=others+sub
    if last:
        x,n,z,m=last[0]
        print(label,'single RR',[x*m/(n*z)*exp(k*sqrt(1/x-1/n+1/z-1/m)) for k in (0,-1.96,1.96)])
    print(label,'subgroup',pool(sub)[:6],'class',pool(allrows)[:6],'OR',odds(allrows))
assert [round(v,2) for v in pool(others+studies)[:5]]==[1.51,1.27,1.80,289.07,0.20]
assert [round(v,2) for v in odds(others+studies)]==[2.05,1.66,2.53]

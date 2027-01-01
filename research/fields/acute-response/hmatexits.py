"""Duloxetine exit crosswalk. Python 3, openpyxl, PyMuPDF, SciPy.
Default checks use public downloads. Optional directory holds v2.zip, iq.pdf, h.pdf, y.pdf.
FDA scan transcription is manual and independent of the PDF text extraction.
"""
from hashlib import sha256
from io import BytesIO
from pathlib import Path
from subprocess import check_output
import sys
from zipfile import ZipFile

import pymupdf
from openpyxl import load_workbook
from scipy.stats import fisher_exact

def fetch(name,url):
    if len(sys.argv)==2:
        return (Path(sys.argv[1])/name).read_bytes()
    return check_output(['curl','-fsSL','--max-time','90',url])

def pdf(name,url,digest):
    data=fetch(name,url)
    assert sha256(data).hexdigest()==digest
    return pymupdf.open(stream=data,filetype='pdf')

def text(doc,page):
    return ' '.join(doc[page-1].get_text().split())

iq=pdf('iq.pdf','https://www.iqwig.de/download/a05-20a_abschlussbericht_snri_bei_patienten_mit_depressionen_v1-1.pdf',
       'ae82aa1222a89d0d951358059951a7aecf676684291d3f70c8af41cdb8ecb3c0')
h=pdf('h.pdf','https://benmeg.com/archives/rxarchives.org/uploads/2/4/4/6/24466638/4689b_online.pdf',
      '5b147146bffddb04db3f43b61257af8bb3e179dbd252dd4770b519c70522c4e2')
y=pdf('y.pdf','https://benmeg.com/archives/rxarchives.org/uploads/2/4/4/6/24466638/4298b_online.pdf',
      '9823d58f9fe57e8ab87b30ae065ef2885becc66e8abf4a8a4409fcf633f253c6')
assert '16 [12.5%] versus 6 [4.3%]' in text(h,3)
assert 'Goldstein 2004 14/91 8/89' in text(iq,246)
assert 'Goldstein 2004 14/91 8/87' in text(iq,247)
assert 'Completed Acute Phase but had A.E. 1(1.0%) 2(2.2%) 2(1.9%) 3(3.1%)' in text(y,10)
assert 'Adverse event 1(1.0%) 2(2.2%) 2(1.9%) 1(1.0%)' in text(y,10)
assert 'adverse event 2 (2.0) 4 (4.3) 4 (3.9) 4 (4.1)' in text(y,25)

with ZipFile(BytesIO(fetch('v2.zip','https://data.mendeley.com/public-api/zip/83rthbp8ys/download/2'))) as z:
    fn,=[s for s in z.namelist() if s.endswith('.xlsx')]
    data=z.read(fn)
assert sha256(data).hexdigest()=='16743cadb138a9fe35561c49c6c32aee382d236a49ae5063cce5385707c00afc'
rows=dict(enumerate(load_workbook(BytesIO(data),read_only=True,data_only=True)['DATA'].values,1))
# IQWiG Table 44, acute rows in table order. Each tuple is workbook row, N, exits.
studies=[
 [(258,128,16),(259,139,6)],[(256,123,17),(257,122,3)],
 [(340,138,17),(339,140,3)],[(274,238,20),(275,240,17)],[(338,151,26),(337,144,13)],
 [(260,95,4),(261,93,3),(262,86,3),(263,93,3)],
 [(242,70,7),(244,33,1),(243,70,3)],[(253,91,14),(255,87,8),(254,89,8)],
 [(245,82,8),(247,37,3),(246,75,5)],[(249,84,13),(251,89,10),(250,90,3)],
 [(272,273,20),(271,274,14),(273,137,8)],
 [(276,93,4),(277,103,4),(278,97,4),(279,99,2)],[(266,207,20),(267,104,9)]]
flat=[item for s in studies for item in s]
for study in studies:
    assert len({rows[i][0] for i,n,x in study})==1
    for i,n,x in study:
        assert rows[i][3]==n
        print(i,rows[i][2],n,rows[i][12],x)
print('studies, arms, missing, match, numeric conflicts',len(studies),len(flat),
      sum(rows[i][12]=='*' for i,n,x in flat),sum(rows[i][12]==x for i,n,x in flat),
      sum(rows[i][12] not in ('*',x) for i,n,x in flat))
# FDA clinical review C-1.F.1, reorder to workbook sequence.
fda=[10,14,8,8]
assert [rows[i][3] for i in range(252,256)]==[86,91,89,87]
assert [rows[i][11] for i in range(252,256)]==[31,38,37,38]
assert sum(fda)==sum(rows[i][12] for i in range(252,256))==40
assert fda[1:]==[14,8,8]
for i,j in [(253,254),(253,255),(258,259)]:
    for ref in (False,True):
        a,b=[(dict((k,x) for k,n,x in flat)[r] if ref else rows[r][12]) for r in (i,j)]
        n,m=rows[i][3],rows[j][3]
        print(i,j,ref,'pp',100*(a/n-b/m),'two-sided Fisher',fisher_exact([[a,n-a],[b,m-b]]).pvalue)

# Direct duloxetine versus placebo, combine all duloxetine doses inside each study.
# Hold the available-study set fixed. Use one placebo per study.
def pool(replace):
    sums=[]
    for key in dict.fromkeys(r[0] for r in list(rows.values())[3:] if r[0]):
        ids=[i for i,r in rows.items() if r[0]==key]
        a=[i for i in ids if str(rows[i][2]).lower().startswith('duloxetine')]
        p=[i for i in ids if str(rows[i][2]).lower()=='placebo']
        if not a or not p or not all(isinstance(rows[i][k],(float,int)) for i in a+p for k in (3,12)):
            continue
        assert len(p)==1
        def group(indices):
            return sum(replace.get(i,rows[i][12]) for i in indices),sum(rows[i][3] for i in indices)
        x,n=group(a)
        y,m=group(p)
        sums.append((x*(m-y)/(n+m),y*(n-x)/(n+m),100*(x/n-y/m)))
    u,v,d=zip(*sums)
    print('studies, MH OR, mean pp',len(sums),sum(u)/sum(v),sum(d)/len(d))

changes={253:14,254:8,255:8,259:6}
pool({})
pool(changes)
pool({**changes,276:4,277:4,278:4,279:2})

"""Check PLOS Medicine e1002371 against Table 3 and supplementary S3."""
from pathlib import Path
from xml.etree import ElementTree as ET
from zipfile import ZipFile
from hashlib import sha256
from math import exp, sqrt, log
from scipy.stats import fisher_exact
import sys

def source(i,h):
    p=Path(sys.argv[i])
    assert sha256(p.read_bytes()).hexdigest()==h
    return p
root=ET.parse(source(1,"3301b21d85be8d572dd54fe83868aee228001cdaef32163b3ac1856e7d06ae3a"))
table=list(root.iter('table'))[2]
rows=[[''.join(c.itertext()).strip() for c in row] for row in table.iter('tr')]
assert 'morbidity' in rows[20][1] and '3-month' in rows[23][1]
print('continuous',rows[4])
print('categorical',rows[23])
text=' '.join(''.join(p.itertext()) for p in root.iter('p'))
assert '21.15% versus 38.65%' in text and '1.7–3.0' in text
def counts(s):
    return tuple(map(int,s.split()[0].split('/')))
a,n=counts(rows[23][2])
b,m=counts(rows[23][3])
def sole(p,n):
    k,=[k for k in range(n+1) if abs(20000*k-2*p*n)<=n]
    return k
x,y=sole(2115,n),sole(3865,m)
for name,u,v in [('table',a,b),('prose conditional on same N',x,y)]:
    odds=v*(n-u)/(u*(m-v))
    se=sqrt(sum(1/t for t in (u,v,n-u,m-v)))
    print(name,u,n,v,m,'gap pp',100*(v/m-u/n),'OR',odds,'Wald',
          odds*exp(-1.96*se),odds*exp(1.96*se),'Fisher',fisher_exact([[u,n-u],[v,m-v]]).pvalue)
assert (x,n,y,m,a,b)==(33,156,63,163,39,59)
print('minimum log interval width for crude Wald',2*1.96*sqrt(4/n+4/m),
      'maximum prose width with rounding',log(3.05/1.65))
with ZipFile(source(2,"3159f518457bddf64a0f78cb91e207e2bc3f446547a30c6e254967deb701774f")) as z:
    doc=ET.fromstring(z.read('word/document.xml'))
    s=' '.join(''.join(p.itertext()) for p in doc.findall('.//{*}p'))
    assert '1.45 (95% CI, 0.07 - 2.82' in s and '518 women' in s
    print('S3 overall',s[s.index('1.45 (95% CI'):][:40])

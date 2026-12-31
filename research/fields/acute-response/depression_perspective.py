"""Reconstruct PMC7510122 Table 2, preserving report and comparison IDs."""
from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
from urllib.request import urlopen
from xml.etree import ElementTree as ET

url='https://pmc-oa-opendata.s3.amazonaws.com/PMC7510122.1/PMC7510122.1.xml'
raw=urlopen(url,timeout=30).read()
assert sha256(raw).hexdigest()=='0ef6f71fb9879d54241ce32e34672cd47c43ecda5604540ddf176529cd967c08'
rows={}
carry={}
for line in ET.fromstring(raw).findall(".//table-wrap[@id='Tab2']//tbody/tr"):
    cells=iter(line)
    row=[]
    for i in range(13):
        if i in carry:
            v,n=carry.pop(i)
        else:
            c=next(cells)
            v=''.join(c.itertext()).strip().replace('−','-').replace('\u2009','').replace(',','')
            n=int(c.get('rowspan','1'))
        if n>1:
            carry[i]=v,n-1
        row.append(v)
    assert next(cells,None) is None
    rows[int(row[1])]=row
assert not carry and list(rows)==list(range(1,93))
def vector(i):
    return tuple(F(rows[i][j]) for j in (2,3,6,7))
for i in (9,10,11):
    assert vector(i)==vector(i+52)
    assert rows[i][10:]==rows[i+52][10:]
assert tuple(x-y for x,y in zip(vector(10),vector(9)))==vector(11)
for label,drop in [('printed',set()),('one HTA-SADD report',{61,62,63})]:
    rr=[v for i,v in rows.items() if i not in drop]
    print(label,len(rr),len(set(r[0] for r in rr)),Counter(r[10] for r in rr),Counter(r[11] for r in rr))
    for j in (10,11):
        papers=Counter(r[0] for r in rr if r[j]=='YES')
        print('reports with YES',len(papers),'equal-report mean',sum(papers[k]/n for k,n in Counter(r[0] for r in rr).items())/len(set(r[0] for r in rr)))
    print('missing threshold',sum(r[12]=='NA' for r in rr))
print('conclusion flags', [i for i,r in rows.items() if r[11]!='NO'])
# Numeric sensitivity only. Assumes thresholds in the respective domestic units.
for i,r in rows.items():
    if 'NA' in (r[12],r[2],r[6]):continue
    a,b,c,d=vector(i)
    x,y=F(r[12])*b-a,F(r[12])*d-c
    if (x>0)!=(y>0) or r[11]!='NO':
        print(i,r[11],float(x),float(y))
vary=[]
for i,r in rows.items():
    if r[12]!='NA': continue
    a,b,c,d=vector(i)
    assert b==d and b
    # Open interval of nonnegative thresholds with opposite decisions.
    lo,hi=sorted([a/b,c/d])
    if hi>max(0,lo): vary.append(i)
print('threshold-sensitive NA rows',vary)
assert vary==[13,24,28,51,52]

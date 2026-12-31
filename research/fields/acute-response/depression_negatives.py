"""Audit NO labels using printed precision. Run beside depression_perspective.py."""
import contextlib
from collections import defaultdict
from fractions import Fraction as F
from hashlib import sha256
from io import BytesIO, StringIO
from urllib.request import urlopen
from xml.etree import ElementTree as ET
from zipfile import ZipFile

with contextlib.redirect_stdout(StringIO()):
    from depression_perspective import rows,vector

def half(s):
    return F(1,2*10**len(s.partition('.')[2]))

def classify(r):
    if 'NA' in (r[2],r[3],r[6],r[7]):return 'ratios only'
    a,b,c,d=vector(int(r[1]))
    if r[12]=='NA':
        assert b==d and b
        lo,hi=sorted((a/b,c/d))
        return 'needs threshold' if hi>max(0,lo) else 'invariant for nonnegative threshold'
    k=F(r[12])
    def interval(j):
        mid=k*F(r[j+1])-F(r[j])
        radius=k*half(r[j+1])+half(r[j])
        return mid-radius,mid+radius
    x,y=interval(2),interval(6)
    if min(x[0],y[0])>0 or max(x[1],y[1])<0:return 'same at printed precision'
    if x[0]>0>y[1] or y[0]>0>x[1]:return 'opposite at printed precision'
    return 'check rounding'

groups=defaultdict(list)
for i,r in rows.items():
    if r[11]=='NO':groups[classify(r)].append(i)
assert sum(map(len,groups.values()))==82
assert groups['check rounding']==[15,21,26,37]
assert groups['needs threshold']==[13,24,28,51,52]
assert groups['ratios only']==[74,75]
assert len(groups['same at printed precision'])==53
assert len(groups['invariant for nonnegative threshold'])==18
assert rows[25][11]=='YESc' and classify(rows[25])=='check rounding'
for k,v in groups.items():print(k,len(v),v)

def fetch(i,name,digest):
    data=urlopen(f'https://pmc-oa-opendata.s3.amazonaws.com/PMC{i}.1/{name}',timeout=30).read()
    assert sha256(data).hexdigest()==digest
    return data

for i,sha in [(5236064,'c59dc8b867bd7750670c313443109f7ac00d235efddd79269a6369285deb24da'),
              (5595303,'0f93f05b68a1c142d76a158c59bd5bbf5631025d86aae8ea3b4855830887250b')]:
    t=ET.fromstring(fetch(i,f'PMC{i}.1.xml',sha))
    s=''.join(t.itertext()).replace(' ','').replace(',','')
    assert '16060' in s
    if i==5236064:assert '$9333' in s and '$957' in s
    else:assert '0.006' in s and '−0.002' in s
doc=fetch(5595303,'pmed.1002385.s012.docx','ecfeb48522caf82eb6374ca9c023a8f659a35f9f3fcdca8a25476f9070cfcc84')
root=ET.fromstring(ZipFile(BytesIO(doc)).read('word/document.xml'))
cells={a[0]:a[1:] for tr in root.findall('.//{*}tr') if len(a:=[''.join(c.itertext()) for c in tr.findall('{*}tc')])==5}
assert cells['QALYs gained (SE)'][2:]==['0.011 (0.006, -0.002)','0.092']
def diff(name):
    u,v=cells[name][:2]
    return F(u.split()[0])-F(v.split()[0])
service=diff('Total Health System Costs (SE)')
time=diff('Time costs to service users and families (SE)')
productivity=diff('Productivity losses (SE)')
total=diff('Societal perspective (SE)')
assert abs(service+time+productivity-total)<=F(4,100)
print('Goa differences from rounded means',*map(float,(service,time,productivity,total)))
for i in (51,91):
    a,b,c,d=vector(i)
    print('Goa',i,float(16060*b-a),float(16060*d-c))

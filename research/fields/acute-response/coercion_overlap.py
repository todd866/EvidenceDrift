"""Cross-check screening, then bound simultaneous responses from Table 4 margins."""
from hashlib import sha256
from urllib.request import urlopen
from xml.etree import ElementTree as ET
from math import ceil

def source(i,name,digest):
    raw=urlopen(f'https://pmc-oa-opendata.s3.amazonaws.com/PMC{i}.1/{name}',timeout=30).read()
    assert sha256(raw).hexdigest()==digest
    return raw

# Figure 1, manually read. Exclusions in order of flow.
source(3227658,'pone.0028191.g001.jpg','c74621e03c0bc4e3e8b30771a07b20e2beed65ba7cdcd3c625d8f2f29e240583')
assert 1070+3934==5004 and 1070-260-46==764
assert 4651-728-771-826==2326==2051+225+50
for n,high,low in [(8071,1070,3934),(4651,2051,225)]:
    print('scored, min and max eligible %',*[round(100*r,2) for r in (high/(high+low),high/n,1-low/n)])
assert ceil(2051*8071/4651)-1070==2490

r=ET.fromstring(source(10027751,'PMC10027751.1.xml','0164b4c2f2adde691f3958a423835a4815ffb8de9e1fbf7ce526e89a85615e61'))
def clean(e):
    return ' '.join(''.join(e.itertext()).split())
body=clean(r.find('body'))
assert 'Pakistan (21%)' in body and 'Pakistan (41%)' in body
table=r.findall('.//table-wrap')[3]
lines=[clean(row) for row in table.findall('.//tr')]
for label in ['48 (36.6%)83 (63.4%)','High38 (79%)58 (70%)','High37 (77%)73 (88%)','True19 (40%)57 (69%)']:
    assert any(label in row for row in lines),label
assert 'n = 81; 61.8%' in body

def bounds(n,x,y,z):
    # j is coercion AND relief. Place pressure cases in any j and its complement.
    pairs=[(j,h) for j in range(max(0,x+z-n),min(x,z)+1)
           for h in range(max(0,y+j-n),min(j,y)+1)]
    return [(min(v),max(v)) for v in zip(*pairs)]

lo=bounds(48,38,37,19)
hi=bounds(83,58,73,57)
overall=[(a+c,b+d) for (a,b),(c,d) in zip(lo,hi)]
assert overall==[(41,76),(22,76)]
print('coercion and relief, all three',lo,hi,overall)
print('coercion and reported need at least',96+81-131)

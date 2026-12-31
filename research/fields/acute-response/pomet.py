"""PoMeT Tables 3, 4 (PMC XML) and S6 (visual transcription)."""
from fractions import Fraction as F
from hashlib import sha256
from urllib.request import urlopen
from xml.etree import ElementTree as ET
import re

base="https://pmc-oa-opendata.s3.amazonaws.com/PMC9565889.1/"
def get(name, digest):
    blob=urlopen(base+name,timeout=30).read()
    assert sha256(blob).hexdigest()==digest
    return blob
root=ET.fromstring(get('PMC9565889.1.xml','10666b4d5a80f183311ae17f43a1e41f595393380d482b35e91f16c802f08cd4'))
get('ijerph-19-11985-s001.zip','1c3829245adf0320f56a5960f21d0d3824a417631b61d48ce758aff4b8ce43b0')
def table(i):
    for row in root.findall(f".//table-wrap[@id='ijerph-19-11985-t00{i}']//tbody/tr"):
        yield [''.join(c.itertext()).strip().replace('−','-') for c in row]
def first(s):
    return F(re.match(r'-?[0-9.]+',s.replace('£','').replace(',','')).group())
checks=0
flags=[]
for name,*row in table(3):
    a,b,c,d,e,f,g,h=map(first,row)
    for label,x,y,z in [('before',a,b,c),('during',d,e,f),('PoMeT change',a,d,g),('usual change',b,e,h)]:
        checks+=1
        if abs(x-y-z)>F(3,2):
            flags.append((name,label,int(x-y),int(z)))
print(checks,flags)
assert checks==172 and len(flags)==5
main=[tuple(map(first,r[1:4])) for r in table(4)]
assert main==[(270,F('-.0177'),-15254),(-458,F('-.0175'),26171)]
s6=[(2038,F('-.0175'),-110162),(1310,F('-.0178'),-74857)]
for c,q,r in main+s6:
    costs=[abs(c)+h for h in (-F(1,2),F(1,2))]
    losses=[abs(q)+h for h in (-F(1,20000),F(1,20000))]
    lo,hi=min(costs)/max(losses),max(costs)/min(losses)
    ok=lo<=abs(r)+F(1,2) and hi>=abs(r)-F(1,2)
    print(c,float(q),r,'possible magnitudes',float(lo),float(hi),ok,'net',*[float(k*q-c) for k in (20000,30000)])
    assert ok==((c,q,r) in main)

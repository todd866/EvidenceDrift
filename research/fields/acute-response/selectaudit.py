"""Check published biopsy strategies, review transmission and counterfactual rankings."""
from hashlib import sha256
from urllib.request import urlopen
import xml.etree.ElementTree as E
from fractions import Fraction as F
import re

def read(id,pin,table):
    data=urlopen(f'https://pmc-oa-opendata.s3.amazonaws.com/PMC{id}.1/PMC{id}.1.xml',timeout=30).read()
    assert sha256(data).hexdigest()==pin
    root=E.fromstring(data)
    return [[' '.join(''.join(c.itertext()).split()) for c in r]
            for r in root.findall('.//table-wrap')[table-1].findall('.//tr')]
m=read(8122883,'17a2397c15b0e6bcaf6183557a4b294c72020b34f9aa3cb8a2fe4de2626957f7',3)
h=read(8616754,'e2f9eb99e025082c366d148f684a5f824f325ab6f4bb7aa1ac7db69d5348af04',2)
r=read(12032181,'45101716287ec1903994b636affdc75879fb63694cbb540c0708b7f5a6f45aaa',2)
def reviewed(name):return next(row[-2:] for row in r if row[0].startswith(name))
assert reviewed('Maggi')==['6/62 (6.5%)','142/310 (46%)']
assert reviewed('Rajendran')[0]=='33/623 (5.3%)61/623 (9.8%)'
assert reviewed('Hendriks')[0]=='24/183 (13%)3/183 (1.6%)'
assert m[5+2][-3]=='116 (53.9)' and m[7+2][-1]=='6 (6.5)'
def identity(a,b,both,either):
    assert a+b==both+either
policies={0:(0,0),8:(62,310)}
for i,row in enumerate(m[3:],1):
    skipped,pc,mpc,cs,mcs=[int(s.split()[0]) for s in row[1:]]
    assert row[0]==f'strategy {i}'
    assert (pc+mpc!=104)==(i==5)
    assert (cs+mcs!=62)==(i==7)
    policies[i]=(cs,310-skipped)
for total,v in zip([310,104,62],[[policies[i][1] for i in range(1,8)],[int(row[2].split()[0]) for row in m[3:]],
          [policies[i][0] for i in range(1,8)]],strict=True):
    a,b,c,d,e,f,g=v
    identity(a,b,d,f)
    identity(a,c,e,g)
    print('SelectMDx +/- by MRI 1-2,3,4-5',[a-d,d-e,e],[total-f,b-c-(d-e),c-e])
assert policies[7]==(58,168)
print('missed',62-policies[7][0],104-int(m[7][2].split()[0]))
high=[int(row[8].strip('()')) for row in h[2:]]
assert high==[165,174,159,180]
identity(*high)
assert [183-v for v in high[-2:]]==[24,3]
for k in (58,56):
    policies[7]=(k,168)
    scores={i:t-F(15,100)*n for i,(t,n) in policies.items()}
    print(k,'winner',max(scores,key=scores.get),{i:float(v) for i,v in scores.items()})
    left=max(F(t-k,n-168) for t,n in policies.values() if n>168)
    right=min(F(k-t,168-n) for t,n in policies.values() if n<168)
    print('strict win requires p above',left,'and below',right)

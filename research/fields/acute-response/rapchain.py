"""Check UK recruitment and follow-up against the open BMJ report.
The registry and clearinghouse comparisons in the note are manual.
"""
from urllib.request import urlopen
from xml.etree import ElementTree as ET
from hashlib import sha256

url='https://www.ebi.ac.uk/europepmc/webservices/rest/PMC3465253/fullTextXML'
xml=urlopen(url,timeout=60).read()
print('source digest',sha256(xml).hexdigest())
root=ET.fromstring(xml)
s=' '.join(' '.join(''.join(p.itertext()).split()) for p in root.iter('p'))
for text in ['Of 66 schools invited to take part in the study, eight agreed',
             'remaining 28 year groups were randomly allocated',
             '5503 eligible participants, 5030 (91.4%) consented',
             '1064 (21.2%) were defined at baseline',
             'two separate occasions about two weeks apart',
             '846 (79.5%) high risk participants',
             '296/392','242/298','308/374']:
    assert text in s,text
arms={'RAP-UK':(296,392),'attention control':(308,374),'usual provision':(242,298)}
observed,total=map(sum,zip(*arms.values()))
assert (observed,total)==(846,1064)
for name,(n,d) in arms.items():
    print(name,n,d,round(100*n/d,1))
print('high risk among consenting',round(100*total/5030,1))
print('observed among high risk',round(100*observed/total,1))
print('observed high risk among consenting',round(100*observed/5030,1))

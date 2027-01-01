"""Read VIVRE supplementary table 2 and the study record. Python and curl."""
from decimal import Decimal as D
from hashlib import sha256
from io import BytesIO
from pathlib import Path
from subprocess import check_output
from zipfile import ZipFile
import json
import sys
from xml.etree import ElementTree as ET

def fetch(name,url):
    if sys.argv[1:]:
        return (Path(sys.argv[1])/name).read_bytes()
    return check_output(['curl','-fsSL','--max-time','45',url])

p = json.loads(fetch('vivre.json','https://clinicaltrials.gov/api/v2/studies/NCT04448431'))['protocolSection']
assert p['statusModule']['lastUpdateSubmitDate']=='2022-02-11'
for outcome in p['outcomesModule']['secondaryOutcomes']:
    if 'FAST' in outcome['measure'] or 'work subscale' in outcome['measure']:
        print(outcome['measure'])
doc = fetch('viv2.docx','https://static.cambridge.org/content/id/urn%3Acambridge.org%3Aid%3Aarticle%3AS1092852924000610/resource/name/S1092852924000610sup002.docx')
assert sha256(doc).hexdigest()=='c81c165e535caa059f3b59bfa1351c34d1ec4aa77fa7705cf50da18bfc722b30'
xml = ET.fromstring(ZipFile(BytesIO(doc)).read('word/document.xml'))
v = [[''.join(t.text or '' for t in c.findall('.//{*}t')).strip()
      for c in r.findall('{*}tc')] for r in xml.findall('.//{*}tr')]
assert len(v)==34 and all(len(r)==9 for r in v[2:])
domains = [3,8,14,20,23,30]
assert [v[i][0] for i in domains]==['Autonomy','Occupational functioning',
    'Cognitive functioning','Financial issues','Interpersonal relationships','Leisure time']
items = [i for i in range(4,33) if i not in domains]
assert len(items)==24 and v[12][0]=='Occupational earnings'
for i in [2,*domains,33,*range(9,14)]:
    print(v[i][0],int(v[i][1])+int(v[i][4]),v[i][-2],v[i][-1])
for family in [list(range(9,14)),items]:
    ps = [D(v[i][-1]) for i in family]
    assert min(ps)-D('.005') > D('.05')/len(ps)
    print('items, nominal, Holm rejections',len(ps),sum(x<D('.05') for x in ps),0)
# Employment counts from the additional paper. Intersection bounds require no independence.
lo = hi = 0
for col,n in [(1,179),(4,181)]:
    counts = [int(v[i][col]) for i in range(9,14)]
    lo += max(0,sum(counts)-4*n)
    hi += min(counts)
print('possible common occupational item sample',lo,hi)
assert (lo,hi)==(117,283)
# Absolute-change marker flags read manually from primary supplement figure 1.
absolute = {3,23}
relative = {i for i in domains if D(v[i][-1].lstrip('< '))<D('.05')}
assert relative=={3,14}
print('domain thresholds differ',[v[i][0] for i in sorted(absolute^relative)])

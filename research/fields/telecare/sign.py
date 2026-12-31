"""Source check on two primary tables and the systematic review."""
from hashlib import sha256
from pathlib import Path
import sys
import xml.etree.ElementTree as ET
from decimal import Decimal as D

root=Path(sys.argv[1])
def tables(file,digest):
    raw=(root/file).read_bytes()
    assert sha256(raw).hexdigest()==digest
    def clean(x):
        return ' '.join(''.join(x.itertext()).split()).replace('−','-').replace(',','').replace('- ','-')
    return [[[clean(c) for c in tr] for tr in table.iter('tr')]
            for table in ET.fromstring(raw).findall('.//body//table-wrap')]
stroke=tables('4696099.xml','9f872cf4cf1b97ebbee07282746c15b45164d9ba14d96d6aa75826253c06ae26')
care=tables('3849827.xml','76322398942169fd50958a4c59753edcba23f89d4adc03db42ce1b75fce66f5a')
review=tables('review.xml','0ef6f71fb9879d54241ce32e34672cd47c43ecda5604540ddf176529cd967c08')
def row(table,key):
    found,=[r for r in table if key in r]
    return found
def difference(r):
    return D(r[3].split()[0])-D(r[5].split()[0])
hc=next(r for r in stroke[1] if r[0]=='Subtotal')
print('arm cost difference, adding separately listed intervention',difference(hc),
      difference(hc)+difference(row(stroke[1],'Intervention costs')))
for r in stroke[3]:
    if r[0] in ('Healthcare perspective','Base case HADS','Base case QALY'):
        ne,se,sw,nw=map(int,r[-4:])
        assert ne+se+sw+nw==100
        print(r[:3], 'positive cost percent',ne+nw)
r=row(review[1],'85')
assert r[2:4]==['1281','0.01'] and r[6:8]==['-1913','0.01']
print('review 85',r[1:])
for v in [1281.4,-1281.4,-1912.6]:
    print('net benefit at 40k using .01',round(400-v,1))
dyad=row(care[2],'Total patient-caregiver dyad')
informal=row(care[2],'Informal care')
absent=row(care[2],'Absenteeism')
total,unpaid,work=[int(x[-2]) for x in (dyad,informal,absent)]
assert (total,unpaid,work)==(4149,4017,57)
direct=total-unpaid-work
assert int(row(review[1],'36')[2])==direct==75
print('pair net benefits direct, adding absence, full',*[1200-c for c in (direct,direct+work,total)])
print('MIR review implied',20000*D('0.00935')-463)
print('TREAD net benefit',30000*D('.014')-296,30000*D('.014')-296-1517)

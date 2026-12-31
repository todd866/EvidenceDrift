"""Wan Figure 2B. Enumerate choices of reports, retaining trial identity."""
from contextlib import redirect_stdout
from io import StringIO
from itertools import product
from math import sqrt
from pathlib import Path
from hashlib import sha256
from zipfile import ZipFile
import sys
import xml.etree.ElementTree as ET

with redirect_stdout(StringIO()):
    from wan_path import rows, pool

if len(sys.argv) == 2:
    # Supplement 3, PMC12020291.1, 12888_2025_6843_MOESM3_ESM.xlsx
    source = Path(sys.argv[1])
    assert sha256(source.read_bytes()).hexdigest() == 'c97d59d690d1a68a780574154b57633006de4acfc3ae06d10e59b4fd05a6e70c'
    with ZipFile(source) as z:
        ss = [''.join(n.itertext()) for n in ET.fromstring(z.read('xl/sharedStrings.xml'))]
        def read(c):
            v = c.findtext('{*}v')
            return ss[int(v)] if c.get('t') == 's' else v
        records = [[read(c) for c in r] for r in
                   ET.fromstring(z.read('xl/worksheets/sheet1.xml')).findall('.//{*}row')]
        pairs = {r[1]:r[2:] for r in records if r and r[0] == 'Strik et al.'}
        assert len(pairs['2000']) == 12 and pairs['2000'] == pairs['2006']
        print('Strik fields match:',len(pairs['2000']))

weights = dict(zip(rows,[1305,1295,1146,1295,1158,1313,1282,1206]))
assert sum(weights.values()) == 10000
print('paired rows, %',sum(weights[k] for k in ['Zuidersma','vanMelle','Strik00','Strik06'])/100)
for mind, strik in product(('vanMelle','Zuidersma'),('Strik00','Strik06')):
    d = {k:rows[k] for k in (mind,strik,'Berkman','Glassman','Vasiuk','Smolderen')}
    a = pool(d)
    d.pop('Smolderen')
    b = pool(d)
    d.pop('Vasiuk')
    c = pool(d)
    d['Glassman'] = (-.14,-.35,.06)
    print(mind,strik,a,b,c,pool(d))
# Fixed-effect diagnostic for Figure 2C versus main random-effects result.
def fixed(data):
    w = [(3.92/(u-l))**2 for x,l,u in data.values()]
    mu = sum(a*b[0] for a,b in zip(w,data.values()))/sum(w)
    return tuple(round(mu+z/sqrt(sum(w)),3) for z in (0,-1.96,1.96))

print('fixed',fixed(rows),'random',pool(rows))
for k in rows:
    sub = {i:v for i,v in rows.items() if i != k}
    print('omit',k,fixed(sub),pool(sub))
    assert fixed(sub)[2] < 0 and pool(sub)[2] < 0

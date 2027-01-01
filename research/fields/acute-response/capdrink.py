"""Recalculate Figures 2 and 3. Standard library. Optional --source checks Table B1."""
from math import exp, log, sqrt, erfc
from hashlib import sha256
from io import BytesIO
from urllib.request import urlopen
from zipfile import ZipFile
import sys
import xml.etree.ElementTree as ET

if '--source' in sys.argv:
    url = 'https://pmc-oa-opendata.s3.amazonaws.com/PMC8789601.1/mmc2.docx'
    data = urlopen(url, timeout=45).read()
    assert sha256(data).hexdigest() == '0304ed05240082d1e5541f2f7131b4c992ea769e245983f7baac4b2b69404df7'
    root = ET.fromstring(ZipFile(BytesIO(data)).read('word/document.xml'))
    rows = [''.join(row.itertext()).replace(' ', '') for row in root.findall('.//{*}tr')]
    for key in ('Monthlybingedrinking1.150.39-3.42', 'Weeklybingedrinking0.850.17-4.26',
                'Highmonthlyalcoholconsumption0.870.39-1.90'):
        assert any(key in row for row in rows)

# Log odds and SE, Debenham first, then Haug (Fig 2 only), Slade and Teesson.
alcohol = [(-.58,.286), (-.342,.19), (-.223,.295), (-1.386,.369)]
binge = [(-.968,.486), (-.635,.748), (-1.897,.682)]


def ci(odds, lower, upper):
    return log(odds), log(upper/lower)/3.92


def pool(label, rows):
    df = len(rows)-1
    def calc(tau2):
        w = [1/(s*s+tau2) for _,s in rows]
        m = sum(v*x for v,(x,_) in zip(w,rows))/sum(w)
        return w, m, sum(v*(x-m)**2 for v,(x,_) in zip(w,rows))
    w, _, q = calc(0)
    tau2 = max(0, (q-df)/(sum(w)-sum(v*v for v in w)/sum(w)))
    w, m, residual = calc(tau2)
    se = 1/sqrt(sum(w))
    z = [round(exp(m+k*se), 2) for k in (0,-1.96,1.96)]
    # Modified Knapp-Hartung with a floor of one on the variance multiplier.
    radius = {2:4.30265273, 3:3.18244631}[df]*se*sqrt(max(1,residual/df))
    print(label, z, round(erfc(abs(m)/se/sqrt(2)), 5),
          'mKH', [round(exp(m+k*radius),2) for k in (-1,1)])
    return z


assert pool('Fig 2', alcohol) == [.56,.37,.86]
assert pool('Fig 3', binge) == [.32,.16,.64]
pool('Fig 2 MI', [ci(.87,.39,1.90)] + alcohol[1:])
for label, row in [('weekly Table 3', ci(.38,.15,1.01)), ('monthly Table 3', ci(.61,.31,1.18)),
                   ('weekly MI', ci(.85,.17,4.26)), ('monthly MI', ci(1.15,.39,3.42))]:
    pool(label, [row] + binge[1:])
    pool(label+' with Slade coefficient', [row, (-.64,.72), binge[2]])

m, se = ci(.85,.17,4.26)
print('Weekly MI normal-reference p from CI width', round(erfc(abs(m)/se/sqrt(2)), 3))

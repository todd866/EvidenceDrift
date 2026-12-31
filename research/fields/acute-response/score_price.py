"""PMC9393567 Table 4. Fixed published point estimates, no simulated patients."""
from fractions import Fraction as F
from itertools import combinations
import sys
import xml.etree.ElementTree as ET

lines = {'sum': (0, 0), 'single': (356, 174), 'two': (503, 257), 'bi': (486, 185)}
if len(sys.argv) == 2:
    tables = ET.parse(sys.argv[1]).findall('.//table-wrap')
    def rows(i):
        return [[' '.join(''.join(c.itertext()).split()) for c in tr]
                for tr in tables[i].findall('.//tr')]
    assert rows(0)[1][2] == '4252'
    assert rows(0)[-2][2].startswith('568 ')
    for row in rows(2)[2:]:
        assert sum(map(int, row[2:6])) == 4542
    def read(cell):
        return F(cell.split()[0].replace('−', '-')) * 10000
    data = [(read(r[2]), -read(r[3])) for r in rows(3)[1:]]
    assert data == list(lines.values())[1:]

def switches(p):
    assert 0 < p < 1
    for (i, (s, f)), (j, (t, g)) in combinations(lines.items(), 2):
        r = (1-p)*(g-f)/(p*(t-s))
        gains = {k: p*r*x - (1-p)*y for k, (x, y) in lines.items()}
        if r >= 0 and gains[i] == gains[j] == max(gains.values()):
            yield r, i, j

for p in [F(1, 20), F(1, 10), F(568, 4252), F(1, 5)]:
    boundary = sorted(switches(p))
    assert [r*p/(1-p) for r, _, _ in boundary] == [F(185,486), F(72,17)]
    print(p, [(round(float(r), 3), i, j) for r, i, j in boundary])
    for k, (s, f) in lines.items():
        print(k, 'per 10000: net extra true and false positives',
              round(float(p*s), 2), round(float((1-p)*f), 2))

"""Replay the archived 2023 AUA/SUO statement 15 evidence paragraph."""
from urllib.request import urlopen
from hashlib import sha256
import xml.etree.ElementTree as E
from fractions import Fraction as F
import re

def source(id,pin):
    raw=urlopen(f'https://pmc-oa-opendata.s3.amazonaws.com/PMC{id}.1/PMC{id}.1.xml',timeout=30).read()
    assert sha256(raw).hexdigest()==pin
    return E.fromstring(raw)
def text(r):
    return ' '.join(''.join(r.itertext()).split())
guide=source(11321723,'cebfc14e7d5020157505bd620ff618a6745d9431006e1421b03e170e5c7a7a7e')
trial=source(9870590,'9e838cdaa0277483eb05b3fb489503eff020ec7ad3e9eca17d3a0253c151aa48')
review=source(11394632,'3aa03dd760ab4fc916e3963d8090e1ca80887d4b25c41e42f0ac6a74eed1d2b4')
assert '1910038' in text(guide.find(".//ref[@id='R10']"))
assert '2209454' in text(guide.find(".//ref[@id='R11']"))
assert any('2103' in text(p) and '8.8%' in text(p) for p in review.findall('.//body//p'))
p=next(p for p in guide.findall('.//body//p') if '27% reduction' in text(p))
assert all(v in text(p) for v in ['PI-RADS 3 to 5','50% reduction','1.2% to 0.6%','1.1% to 0.8%'])
assert 'R11' in [x.get('rid') for x in p.findall('.//xref')]
def rows(k):
    return [[text(c) for c in r] for r in trial.findall('.//table-wrap')[k-1].findall('.//tr')]
a=rows(2)
def number(s):return int(s.split(' ')[0].replace(',',''))
arms=[5994,11986]
assert all(f'{n:,}' in ' '.join(a[0]) or str(n) in ' '.join(a[0]) for n in arms)
for j in [8,9,15,16,21,22]:
    r=a[j]
    assert r[0].startswith('Clinically')
    data=[s.split(' ')[0].replace(',','').split('/') for s in [r[1],r[3]]]
    x,y=[F(int(d[0]),int(d[1]) if len(d)>1 else n) for d,n in zip(data,arms)]
    assert round(float(y/x),2)==float(r[4].split()[0])
    print(j,float(100*x),float(100*y),float(100*(1-y/x)),r[4])
b=rows(3)
def block(start):
    group=b[start:start+6]
    assert [r[0] for r in group[-3:]]==['PI-RADS 3','PI-RADS 4','PI-RADS 5']
    def parse(r):
        cells=[int(re.match(r'\d+',v)[0]) for v in r[1:]]
        assert len(cells)==6
        assert all(int(k)==sum(cells) for k in re.findall(r'/(\d+)', ' '.join(r[1:])))
        return (sum(cells),cells[2],sum(cells[3:]))
    def add(rs):return tuple(map(sum,zip(*map(parse,rs))))
    assert add(group)==parse(b[start+6])
    return [add(group[:2]),add(group[2:3]),add(group[3:])]
ref,exp=block(3),block(11)
assert ref==[(23,1,1),(240,40,9),(142,31,58)]
assert exp==[(41,7,4),(488,0,2),(267,59,104)]
for k in [1,2]:
    assert [sum(r[k] for r in g) for g in [ref,exp]]==[number(a[7+k][i]) for i in [1,3]]
    terms=[F(y[k],arms[1])-F(x[k],arms[0]) for x,y in zip(ref,exp)]
    print(k,'positive scan risks',*[float(100*F(g[-1][k],g[-1][0])) for g in (ref,exp)])
    print('per 10000 screened',*[round(float(v*10000),3) for v in terms+[sum(terms)]])

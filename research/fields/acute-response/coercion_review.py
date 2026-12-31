"""Audit all supplementary study links and the Italian EUNOMIA result."""
from collections import Counter
from hashlib import sha256
from urllib.request import urlopen
from xml.etree import ElementTree as ET
import re

def paper(i,h):
    raw=urlopen(f'https://pmc-oa-opendata.s3.amazonaws.com/PMC{i}.1/PMC{i}.1.xml',timeout=30).read()
    assert sha256(raw).hexdigest()==h
    return ET.fromstring(raw)

def clean(t):
    return ' '.join(''.join(t.itertext()).split())

r=paper(12459180,'abde94d4050dd6edfe372ba240039d9d9c6783a7632aef1285d15f8dcbc6aec2')
refs={int(x.get('id')[3:]):clean(x) for x in r.findall('.//ref') if x.get('id','').startswith('CIT')}
links={}
rows={}
for tr in r.findall('.//table-wrap//tr'):
    cells=[clean(x) for x in tr.findall('td')]
    if not cells:continue
    i=int(cells[0].split('.')[0])
    x,=tr.findall('.//xref')
    links[i]=int(x.get('rid')[3:])
    rows[i]=cells
    assert links[i] in refs
assert set(rows)==set(range(1,113))
dup={j:[i for i in links if links[i]==j] for j,n in Counter(links.values()).items() if n>1}
assert dup=={70:[18,69],63:[57,58]}
assert 'suicide' in rows[58][-1] and 'inpatient suicide' in refs[98]
assert 'Ireland' in rows[69] and 'O’Donoghue' in refs[117]
assert rows[94][2]=='Portugal' and 'Silva B' in refs[10]
print(len(links),len(set(links.values())),dup)
# Candidate remapping based on bibliography, not automatic identity matching.
repaired={**links,58:98,69:117}
assert len(set(repaired.values()))==112
print('rows in the 17-citation coercion cluster',[i for i,j in repaired.items() if j in [10,11,15,*range(18,32)]])
for ids in [[27,44,86],[28,36,37],[57,58],[67,68]]:
    print('manual review queue',[(i,repaired[i],rows[i][0].split()[1]) for i in ids])

it=paper(6536685,'3eb58de8d34f665c85ee33fcff4c759d47d44032bafe3d7a625cfa2524c067c1')
def table(k):
    return [[clean(x) for x in t] for t in it.findall(f'.//table-wrap[@id="T{k}"]//tr')]
a,b,c=map(table,[1,3,4])
for j in (1,3):
    for row in table(j):
        if len(row)<4 or '% (N)' not in row[0]:continue
        vals=[re.findall(r'\((\d+)[)=]',v) for v in row[1:-1]]
        if all(len(v)==1 for v in vals):
            print(j,row[0],*[v[0] for v in vals])
assert a[1][1:4]==['52.7 (155)','55.8 (92)','34.9 (45)']
assert b[2][1:3]==['67.9 (57)','46.7 (98)']
assert b[-1][1:3]==['6.9 (1.9)','7.7 (1.4)']
assert 'linear regression' in clean(it) and 'Odds Ratio' in clean(it)
assert 'OR: –0.2' in rows[86][-1]
models=[(x[0],*map(float,x[1:4])) for x in c[6:] if len(x)==5 and x[1]]
negative=[name for name,v,l,h in models if v<0]
outside=[name for name,v,l,h in models if not l<=v<=h]
print(len(models),'negative',negative,'outside',outside)
assert (len(models),len(negative),len(outside))==(14,7,4)
for f in [9.6185,9.6195]:
    adj=1-293/(279+14*f)
    print('classical OLS implied adjusted R2',adj)
    assert adj<.3095

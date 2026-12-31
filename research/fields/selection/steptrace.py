"""Step Up baseline consistency and citation-context coverage."""
from pathlib import Path
import sys,json,re,hashlib,xml.etree.ElementTree as E
from fractions import Fraction as F
root=Path(sys.argv[1])
xml=(root/'PMC3072336.xml').read_bytes()
assert hashlib.sha256(xml).hexdigest()=='9e44a22f86d70a4e2dae842d6e5cb442968dde89c6caba618ed4372e10329bec'
def text(x):return ' '.join(''.join(x.itertext()).split())
a=E.fromstring(xml)
t=[[text(c) for c in r] for r in next(a.iter('table-wrap')).iter('tr')]
assert 'Usual Care(n = 25)' in t[0][2] and 'Experimental(n = 27)' in t[0][3]
def split(s):
    return tuple(map(int,re.fullmatch(r'(\d+) \((\d+)%\)',s).groups()))
rows={r[0]:list(map(split,r[1:4])) for r in t[1:11] if r[1]}
assert len(rows)==8
for arm in (1,2):
    print('stage sum',sum(rows[k][arm][0] for k in ['Precontemplation','Contemplation','Preparation']))
for ns in [(25,27),(27,25)]:
    misses=[(k,n,x,p) for k,v in rows.items() for (x,p),n in zip(v[1:],ns) if abs(F(100*x,n)-p)>F(1,2)]
    print(ns,'misses',len(misses),misses if len(misses)<4 else '')
print('sum errors',[(k,v) for k,v in rows.items() if v[0][0]!=v[1][0]+v[2][0]])
b=json.loads((root/'stepup.json').read_text())['resultsSection']['baselineCharacteristicsModule']
assert [r['title'] for r in b['groups'][:2]]==['Usual Care','Step Up']
for title in ['Age, Continuous','Sex: Female, Male','Region of Enrollment']:
    m=next(m for m in b['measures'] if m['title']==title)
    print(title,[(x['groupId'],x['value']) for x in m['classes'][0]['categories'][0]['measurements']])
age=next(row for row in t if row[0]=='Age')
print('printed age',age)
edges=json.loads((root/'stepcite.json').read_text())['citationList']['citation']
src=json.loads((root/'stepsrc.json').read_text())['resultList']['result']
assert len(edges)==len(src)==18 and {r['id'] for r in edges}=={r['id'] for r in src}
print('unique DOI families',len({re.sub(r'\.pub\d+$','',r['doi'].lower()) for r in src}))
for r in src:
    if r.get('pmcid') not in {'PMC11263889','PMC10365568','PMC7484775','PMC7291527','PMC4729371','PMC3568722'}:continue
    article=E.parse(root/(r['pmcid']+'.xml'))
    refs={x.get('id') for x in article.iter('ref') if 'step up randomized pilot trial' in text(x).lower() or '21414216' in text(x)}
    assert len(refs)==1
    ps=[text(p) for p in article.iter('p') if any(x.get('rid') in refs for x in p.iter('xref'))]
    assert ps
    print(r['pmcid'],refs,len(ps))
    if '--contexts' in sys.argv:print(*ps,sep='\n')

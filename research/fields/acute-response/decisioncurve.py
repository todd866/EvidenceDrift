"""Reconstruct fixed-policy decision curves. Python standard library."""
from fractions import Fraction as F
from hashlib import sha256
from urllib.request import urlopen
from zipfile import ZipFile
from io import BytesIO
import re
import xml.etree.ElementTree as E
def fetch(name,digest):
    data=urlopen('https://pmc-oa-opendata.s3.amazonaws.com/PMC11027333.1/'+name,timeout=30).read()
    assert sha256(data).hexdigest()==digest
    return data
root=E.fromstring(fetch('PMC11027333.1.xml','b97442719d654eae68c02063dcd362d422f1d14da58a8cfe86071b61e8e53e3d'))
doc=ZipFile(BytesIO(fetch('tqad027_supplementary_data.docx','c906a6aed6a4b74a2126ca31c20901ff04d1e24cb9edf66f21530ad6a2ac22e5')))
supp=E.fromstring(doc.read('word/document.xml'))
def txt(c):return ' '.join(''.join(c.itertext()).split())
def pair(s):return tuple(map(int,re.match(r'(\d+)/(\d+)',s).groups()))
def add(*pairs):return tuple(map(sum,zip(*pairs)))
def sub(a,b):return tuple(x-y for x,y in zip(a,b))
def split(rows):
    assert len(rows)==4 and all(len(r)==5 and r[0]==add(*r[1:]) for r in rows)
    assert all(c[0]==add(*c[1:]) for c in zip(*rows))
    return rows
def period(k):
    tab=supp.findall('.//{*}tbl')[k]
    return split([[pair(txt(c)) for c in r.findall('{*}tc')[1:]] for r in tab.findall('{*}tr')[2:6]])
early,late=period(0),period(2)
tables=root.findall('.//table-wrap')
allrows=split([[pair(txt(c)) for c in r[1:]] for r in tables[3].findall('.//tr') if len(r)==6 and '/' in txt(r[1])])
assert allrows==[[add(x,y) for x,y in zip(a,b)] for a,b in zip(early,late)]
def policies(rows):
    overall,neg,eq,high=rows
    return dict(all=overall[0],MRI=add(eq[0],high[0]),
                low=add(high[0],neg[4],*eq[2:]),high=add(high[0],eq[4]),none=(0,0))
def score(pair,p):
    cancer,n=pair
    return cancer-(n-cancer)*p/(1-p)
def crossing(a,b):
    cases,n=sub(a,b)
    return F(cases,n)
for rows in [early,late,allrows]:
    d=policies(rows)
    diff=sub(d['low'],d['high'])
    assert diff==add(rows[1][4],rows[2][2],rows[2][3])
    print(d,'extra',diff,'crossing',crossing(d['low'],d['high']))
    for p in [F(33,1000),F(10,100),F(15,100)]:
        scores={k:score(v,p) for k,v in d.items()}
        print(p,max(scores,key=scores.get),float(1000*(scores['low']-scores['high'])/d['all'][1]))
assert crossing(d['all'],d['low'])==F(33,1119)
assert crossing(d['low'],d['high'])==F(28,173)
assert sub(d['low'],d['MRI'])==(1,-6)
assert '13.9%' in txt(root) and '897 men' in txt(root)
def count(c):return int(re.search(r'\((\d+)\)',txt(c))[1])
for key,r in zip(['all','MRI','low','high'],tables[4].findall('.//tr')[2:],strict=True):
    tp,n=d[key]
    assert tp==count(r[2]) and (key=='all' or 2055-n==count(r[8]))
    gg1,negative=count(r[4]),count(r[11])
    print(key,'no recorded cancer',n-tp-gg1,'no significant cancer',n-tp,'printed',negative)
    assert negative==n-tp-(gg1 if key=='all' else 0)

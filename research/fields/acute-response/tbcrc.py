"""Read the public TBCRC049 source archive in memory. Print aggregates only."""
from hashlib import sha256
from io import BytesIO
from statistics import mean
from urllib.request import urlopen
from xml.etree import ElementTree as ET
from zipfile import ZipFile
import json

base = 'https://pmc-oa-opendata.s3.amazonaws.com/PMC13035468.1/'
with urlopen(base+'43018_2026_1120_MOESM3_ESM.zip',timeout=60) as r:
    data = r.read()
assert sha256(data).hexdigest() == '9320981e935ed05f8f28398d10738a810ba18ea88983542c497df5855efb4861'
archive = ZipFile(BytesIO(data))


def workbook(fig):
    name, = [n for n in archive.namelist() if 'Fig '+fig in n]
    return ZipFile(BytesIO(archive.read(name)))


def cells(book, idx):
    strings = [''.join(e.itertext()) for e in ET.fromstring(book.read('xl/sharedStrings.xml'))]
    root = ET.fromstring(book.read(f'xl/worksheets/sheet{idx}.xml'))
    return {c.get('r'):strings[int(v.text)] if c.get('t')=='s' else v.text
            for c in root.findall('.//{*}c') for v in c.findall('{*}v') if v.text}


def chart(book, idx, formula, columns, row):
    root = ET.fromstring(book.read('xl/charts/chart1.xml'))
    series, = root.findall('.//{*}numRef')
    assert series.findtext('{*}f') == formula
    cached = sorted(float(e.text) for e in series.findall('.//{*}v') if e.text)
    grid = cells(book,idx)
    values = {c:float(grid[c+row]) for c in columns if grid.get(c+row,'').lstrip('-').isdigit()}
    assert sorted(values.values()) == cached
    return values


def km(rows):
    s = 1
    for time in sorted({t for t,c in rows}):
        events = sum(t==time and c==0 for t,c in rows)
        s *= 1-events/sum(t>=time for t,c in rows)
        if s<=.5:
            return time


surv = cells(workbook('2A'),1)
for label,expected in [('OS',9.99),('PFS',4.14)]:
    rows = [(float(surv['N'+str(i)]),int(surv['O'+str(i)]))
            for i in range(2,36) if surv['M'+str(i)]==label]
    assert len(rows)==17 and round(km(rows),2)==expected
    print(label,len(rows),sum(c==0 for t,c in rows),km(rows))

lasa = workbook('5A')
g = cells(lasa,1)
a = chart(lasa,1,'LASA!$I$33:$W$33','IJKLMNOPQRSTUVW','33')
b = chart(workbook('5B'),2,"'MDASI baseline, lowest score'!$B$5:$N$5",'BCDEFGHIJKLMN','5')
assert (len(a),sum(a.values()),len(b),sum(b.values()))==(11,112,13,-208)
for label,values in [('LASA',list(a.values())),('MDASI',[-x for x in b.values()])]:
    print(label,len(values),mean(values),sum(x>0 for x in values),sum(x<0 for x in values))
assert g['B3']=='Cycle 1' and g['B29']=='End of Study'
changes = []
for col in 'IJKLMNOPQRSTUVWXY':
    if not g.get(col+'3','').isdigit():continue
    baseline = float(g[col+'3'])
    visits = [float(g[col+str(i)])-baseline for i in range(4,30)
              if g.get(col+str(i),'').isdigit()]
    if not visits:continue
    if col not in a:
        assert not any(g.get(col+str(i),'').isdigit() for i in range(4,29))
        continue
    assert max(visits)==a[col]
    changes.append(visits)
assert len(changes)==11
for name,fn in [('first',lambda v:v[0]),('best',max),('mean',mean),('last',lambda v:v[-1])]:
    values=[fn(v) for v in changes]
    print(name,round(mean(values),4),sum(x>0 for x in values),sum(x<0 for x in values))

with urlopen('https://clinicaltrials.gov/api/v2/studies/NCT03501979',timeout=45) as r:
    study=json.load(r)
print('Registry update',study['protocolSection']['statusModule']['lastUpdatePostDateStruct']['date'])
for i in [3,6,8,9]:
    outcome=study['resultsSection']['outcomeMeasuresModule']['outcomeMeasures'][i-1]
    print(i,outcome['title'],outcome['paramType'],[c['categories'][0]['measurements'][0]['value']
                                                 for c in outcome['classes']])

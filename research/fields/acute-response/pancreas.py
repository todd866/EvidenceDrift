"""Public workbook only. Reproduce cross-panel comparisons without plotting data."""
from hashlib import sha256
from io import BytesIO
from urllib.request import urlopen
from xml.etree import ElementTree as ET
from zipfile import ZipFile
from statistics import mean
from collections import defaultdict
import re

url = 'https://pmc-oa-opendata.s3.amazonaws.com/PMC13736498.1/41586_2026_11051_MOESM5_ESM.xlsx'
with urlopen(url, timeout=50) as r:
    raw = r.read()
assert sha256(raw).hexdigest() == '3ac47fa501dde22ad557982de8fd717076515e8c9cda89483ad965ae7592d6e8'
z = ZipFile(BytesIO(raw))
def xml(path):
    return ET.fromstring(z.read('xl/'+path))

strings = [''.join(e.itertext()) for e in xml('sharedStrings.xml')]
rels = {r.get('Id'):r.get('Target') for r in xml('_rels/workbook.xml.rels')}
sheets = {}
for sh in xml('workbook.xml').findall('.//{*}sheet'):
    cells = sheets[sh.get('name')] = {}
    for e in xml(rels[sh.get('{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id')]).findall('.//{*}c'):
        v = e.findtext('{*}v')
        if v and e.get('t','n') in ('s','n'):
            cells[e.get('r')] = strings[int(v)] if e.get('t')=='s' else float(v)

def block(sheet,cols,row,n):
    return [[sheets[sheet][c+str(i)] for i in range(row,row+n)] for c in cols]

def check(data,row):
    center = mean(sum(data,[]))
    between = sum(len(g)*(mean(g)-center)**2 for g in data)
    within = sum((x-mean(g))**2 for g in data for x in g)
    f = between*(len(sum(data,[]))-len(data))/(within*(len(data)-1))
    expected = float(sheets['Statistics']['C'+str(row)].split(',')[0][2:])
    print(row,round(f,6),expected)
    assert float(format(f,'.4g'))==expected

a = block('EDFig5','BCDEFGHI',31,3)
b = block('EDFig6','CDEFGHIJ',40,3)
assert a==b and len(set(sum(a,[])))==24
check(a,391)
check(b,458)
for start,row in [(6,9),(16,16),(26,23)]:
    check(block('Fig2','BCDE',start,6),row)
src = block('Fig2','BCDE',26,6)+block('Fig2','DEBC',6,6)
dst = block('EDFig3','BCDEFGHI',67,6)
check(dst,277)
diff = [[round(y-x,10) for x,y in zip(g,h)] for g,h in zip(src,dst)]
for c,d in zip('BCDEFGHI',diff):
    print(c,d)
print('exact',sum(x==y for x,y in zip(sum(src,[]),sum(dst,[]))))
# Exhaustive vertical six-cell windows, restricted to columns A-Z, first 12 sheets.
for modulus in (None,100):
    seen=defaultdict(list)
    for name,cells in sheets.items():
        if name=='Statistics':continue
        for addr in cells:
            if not re.fullmatch('[A-Z][0-9]+',addr):continue
            vals=[cells.get(addr[0]+str(int(addr[1:])+i)) for i in range(6)]
            if not all(isinstance(x,float) for x in vals) or len(set(vals))<6:continue
            key=tuple(vals) if modulus is None else tuple(round(x*10000)%modulus for x in vals)
            if len(set(key))>=4:seen[key].append((name,addr))
    hits=[v for v in seen.values() if len({n for n,c in v})>1]
    print('modulus',modulus,'windows',sum(map(len,seen.values())),'cross-sheet keys',len(hits))
    print(hits[:14])
assert sum(x==y for x,y in zip(sum(src,[]),sum(dst,[])))==33
assert all(abs(x*100-round(x*100))<1e-8 for x in sum(diff,[]))
assert len(hits)==8 and all({n for n,_ in h}=={'Fig2','EDFig3'} for h in hits)

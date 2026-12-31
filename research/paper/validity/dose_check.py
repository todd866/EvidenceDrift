"""Post hoc check of workbook cell types, trial eligibility and conditional support."""
from turner import extract,dl,hashlib,Path,openpyxl
from itertools import combinations
from collections import Counter
from datetime import datetime
import zipfile,xml.etree.ElementTree as ET
src=Path('turner.xlsx')
assert hashlib.sha256(src.read_bytes()).hexdigest()=='1870eef01893ca6386caeed73b05c61a4d200f48cb5049c999d3f6b850680c97'
book=openpyxl.load_workbook(src,read_only=True,data_only=True)
found=[]
with zipfile.ZipFile(src) as z:
    for i,sheet in enumerate(book,1):
        tree=ET.fromstring(z.read(f'xl/worksheets/sheet{i}.xml'))
        for row in sheet:
            for c in row:
                if c.is_date:
                    raw=tree.find(f".//{{*}}c[@r='{c.coordinate}']/{{*}}v").text
                    print(sheet.title,c.coordinate,row[0].value,row[1].value,c.value.date(),c.number_format,raw)
                    assert c.value==datetime(2021,5,20) and str(row[1].value).strip()=='247'
                    found.append((i,c.coordinate))
assert found==[(1,'C18'),(2,'E17')]
f,j,fn,jn=map(extract,book)
def estimate(source,keep):
    return dl([source[k] for k in sorted(keep)])[0]
represented=set(f)&set(j)|{('des','309'),('des','317')}
assert set(fn)==set(jn) and set(fn)<=represented and len(fn)==12
print('source broad restricted to narrow trial IDs, narrow estimate, changed inputs')
for name,b,n in [('FDA',f,fn),('journal',j,jn)]:
    print(name,estimate(b,n),estimate(n,n),sum(b[k]!=n[k] for k in n))
print('vilazodone counts (narrow eligibility, represented)',sorted(Counter(
    (k in fn,k in represented) for k in f if k[0]=='vil').items()))
def strata(keep):return Counter((k[0],k in fn) for k in keep)
target=strata(represented)
base=estimate(f,f)
observed=estimate(f,represented)-base
shifts=[]
for omit in combinations(sorted(f),5):
    keep=set(f)-set(omit)
    if strata(keep)==target:
        assert {k for k in keep if k[0]=='vil'}=={k for k in fn if k[0]=='vil'}
        shifts.append(estimate(f,keep)-base)
assert len(shifts)==7
print('drug x eligibility sets, at least observed, shifts',len(shifts),sum(x>=observed-1e-12 for x in shifts),sorted(round(x,6) for x in shifts))

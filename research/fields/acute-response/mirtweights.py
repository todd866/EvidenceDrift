"""Python 3, openpyxl, scipy. Optional source cache directory."""
from hashlib import sha256
from itertools import combinations
from io import BytesIO
from pathlib import Path
from urllib.request import urlopen
from xml.etree import ElementTree as ET
from decimal import Decimal
import sys
from openpyxl import load_workbook
from scipy.stats import t

def read(local,remote,digest):
    url='https://pmc-oa-opendata.s3.amazonaws.com/PMC11576391.1/'+remote
    b=(Path(sys.argv[1])/local).read_bytes() if sys.argv[1:] else urlopen(url,timeout=45).read()
    assert sha256(b).hexdigest()==digest
    return b
raw=read('PMC11576391.1','PMC11576391.1.xml','e076a938a9bbb87758af4edd40ef618ce9446b9e759997b97c7da5444d832b58')
text=' '.join(' '.join(ET.fromstring(raw).itertext()).split())
assert 'two follow-up analyses' in text and 'p-range: 0.10 to 0.70' in text
book=load_workbook(BytesIO(read('mhmmc1.xlsx','mmc1.xlsx','e75a8891d266ea671cba33b7029377c2927fb96db2c030600d6607c1e5d6e5b0')),read_only=True,data_only=True)
sheets=[list(w.values)[1:] for w in book]
assert list(map(len,sheets))==[570,342,68]
items=set(range(1,18))
omit=(4,5,6,12,16)
def score(rows,co,day=None):
    select=[r for r in rows if r[0]==co and (day is None or r[4]==day)]
    assert all(r[3]=='MRZ' and (day is None or r[6]==day) for r in select)
    x={r[1]:Decimal(str(r[-8])) for r in select}
    return {i:x[f'HDRS-{i}'] for i in items},x
def sweep(x):
    total=sum(x.values())
    cases=sorted((total-sum(x[i] for i in subset),subset) for subset in combinations(sorted(items),5))
    assert len(cases)==6188
    selected=total-sum(x[i] for i in omit)
    return total,selected,cases
for co in ['SSRI','Placebo','Venlafaxine','Amitriptyline']:
    for d in [7,14,21,28,42,None]:
        x,model=score(sheets[0 if d else 2],co,d)
        total,selected,cases=sweep(x)
        fav=sum(v<0 for v,_ in cases)
        rank=1+sum(v>selected for v,_ in cases)
        print(co,d,model.get('HDRS-17-sum'),total,selected,fav,rank)
        if co=='SSRI' and d==42:
            print('largest four',cases[-4:])
            assert fav==6186 and cases[-1][1]==omit
            assert all(abs(v)>Decimal('.0006') for v,_ in cases)
            print('relative weight break-even',selected/(selected-total))
        if co=='Placebo' and d==42:assert fav==6188
        if co=='Amitriptyline' and d==42:assert fav==0
# Approximate two-sided p from displayed t and df. Bound by +/-0.005 for t.
for sheet in sheets:
    small=[r for r in sheet if float(r[-4])<.0001]
    print('markers',len(small),set(float(r[-4]) for r in small))
    print('approx p range',*map(float,(min(2*t.sf(abs(r[-5]),r[-6]) for r in small),
                                    max(2*t.sf(abs(r[-5]),r[-6]) for r in small))))
    print('robust p below .0001',sum(2*t.sf(abs(r[-5])-.005,r[-6])<.0001 for r in small))
    print('outside marker factor ten',sum(2*t.sf(abs(r[-5])+.005,r[-6])>10*float(r[-4]) or
                                      2*t.sf(abs(r[-5])-.005,r[-6])<float(r[-4])/10 for r in small))
    print('5% disagreements',sum((float(r[-4])<.05)!=(2*t.sf(abs(r[-5]),r[-6])<.05) for r in sheet))
    for r in sheet:
        if (float(r[-4])<.05)!=(2*t.sf(abs(r[-5]),r[-6])<.05):
            print('boundary',r,2*t.sf(abs(r[-8]/r[-7]),r[-6]))
allrows=[r for sheet in sheets for r in sheet]
assert sum(float(r[-4])<.0001 for r in allrows)==136
cross=[r for r in allrows if (float(r[-4])<.05)!=(2*t.sf(abs(r[-8]/r[-7]),r[-6])<.05)]
print('estimate/SE discrepancies',len(cross))
for r in cross[:3]:print(r)
for co in ['SSRI','Placebo','Venlafaxine','Amitriptyline']:
    a=score(sheets[0],co,42)[0]
    b=score(sheets[2],co)[0]
    va={z:v for v,z in sweep(a)[2]}
    vb={z:v for v,z in sweep(b)[2]}
    print(co,'negative both, positive both, different signs',
          sum(va[z]<0 and vb[z]<0 for z in va),sum(va[z]>0 and vb[z]>0 for z in va),
          sum(va[z]*vb[z]<0 for z in va))

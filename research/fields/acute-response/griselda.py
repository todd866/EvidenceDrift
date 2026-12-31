"""Screen V2 of doi:10.17632/83rthbp8ys.2, preserving missing and fractional data."""
from collections import defaultdict
from hashlib import sha256
from io import BytesIO
from pathlib import Path
from sys import argv
from urllib.request import urlopen
from zipfile import ZipFile
from openpyxl import load_workbook
from check import data,pool

if len(argv)>1:
    buf=Path(argv[1]).read_bytes()
else:
    with urlopen('https://data.mendeley.com/public-api/zip/83rthbp8ys/download/2',timeout=60) as res:
        with ZipFile(BytesIO(res.read())) as z:
            name,=[f for f in z.namelist() if f.endswith('.xlsx')]
            buf=z.read(name)
assert sha256(buf).hexdigest()=='16743cadb138a9fe35561c49c6c32aee382d236a49ae5063cce5385707c00afc'
sheet=load_workbook(BytesIO(buf),read_only=True,data_only=True)['DATA']
raw=list(sheet.values)
assert raw[2][11:13]==('Dropouts_total','Dropouts_sideeffects')
rows={i:r for i,r in enumerate(raw,1) if i>=4 and r[0]}
groups=defaultdict(dict)
for i,r in rows.items():
    groups[r[0]].setdefault(r[2],[]).append(i)
assert (len(groups),len(rows))==(522,1199)
for x,y in [(4,3),(6,3),(4,8),(6,8),(8,3),(11,3),(12,11),(6,4)]:
    pairs=[i for i,r in rows.items() if all(isinstance(r[j],(int,float)) for j in (x,y))]
    flags=[i for i in pairs if rows[i][x]>rows[i][y]]
    print((x,y),len(pairs),len(flags),len({rows[i][0] for i in flags}),flags)
    if x==12: assert flags==[644] and len(pairs)==976
    elif y==4: assert len(flags)==17 and len(pairs)==1031
    else: assert not flags
arms=[]
for g in groups.values():
    if 'mirtazapine' in g and 'paroxetine' in g:
        a,=g['mirtazapine']
        b,=g['paroxetine']
        arms.append((a,b))
assert arms==[(604,605),(606,607),(612,613),(642,643),(644,645)]
assert rows[644][11:13]==(0,1)
assert [rows[i][4:8] for i in (612,613)]==[(35,1,20,1),(40,1,23,1)]
def direct(j):
    return [(rows[a][3],rows[b][3],rows[a][j],rows[b][j]) for a,b in arms]
def mh(rs):
    return sum(a*(m-b)/(n+m) for n,m,a,b in rs)/sum(b*(n-a)/(n+m) for n,m,a,b in rs)
drops=direct(11)
print('dropout MH original, one total, omit',mh(drops),mh(drops[:-1]+[(21,21,1,3)]),mh(drops[:-1]))
for j,original in [(4,[r[:2]+r[4:] for r in data[6:9]]),(6,[(139,136,52,42),(128,126,48,35),(99,98,52,35)])]:
    assert original[:2]==direct(j)[:2]
    for rs in [original,direct(j)[:3],direct(j)]:
        print(j,len(rs),pool(rs)[:4])

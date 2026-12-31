"""Join Turner et al. Table 2 and S2/S7 to GRISELDA V2 by protocol, not drug alone."""
from griselda import groups,rows
from collections import Counter
from hashlib import sha256
from io import BytesIO
from math import sqrt
from pathlib import Path
from statistics import mean
from sys import argv
from urllib.request import urlopen
from xml.etree import ElementTree as ET
from openpyxl import load_workbook

def read(file,local,digest):
    buf=(Path(argv[2],local).read_bytes() if len(argv)>2 else
         urlopen("https://pmc-oa-opendata.s3.amazonaws.com/PMC8769343.1/"+file,timeout=30).read())
    assert sha256(buf).hexdigest()==digest
    return buf

t=ET.fromstring(read('PMC8769343.1.xml','turn.xml','43498163314a9ca8bbe12a9b53ce65f7a12e329631e0815cb62f21acb13736b4'))
def sheets(num,digest):
    buf=read(f'pmed.1003886.s0{num}.xlsx',f'turn{num}.xlsx',digest)
    return [list(sh.values)[1:] for sh in load_workbook(BytesIO(buf),data_only=True)]
status,=sheets(13,'5a2ad9ba49431c0efc5c38e30b33801c85a9d947c6c132333b179ec0e8d74b47')
f,j,fn,jn=sheets(18,'1870eef01893ca6386caeed73b05c61a4d200f48cb5049c999d3f6b850680c97')
counts=Counter((r[7],r[8]) for r in status)
print('classified',len(status),counts)
assert len(status)==104
def key(d,s):
    return d.lower().strip(),str(s).split('_')[0].replace(' ','')
new={key(r[5],r[6]):r for r in status if r[4]=='Newer'}
assert len(new)==30
table=list(t.iter('table-wrap'))[1]
seen=set()
matches=[]
for tr in list(table.iter('tr'))[1:]:
    cells=[''.join(v.itertext()).strip() for v in tr]
    if len(cells)==8: d=cells.pop(0).split()[0]
    if len(cells)==6 and cells[0]=="317":cells.append("shared paper with 309")
    code,reg=cells[:2]
    k=key(d,code)
    assert k not in seen and new[k][7]==cells[-2].lower()
    seen.add(k)
    token=reg if reg.startswith('NCT') else ('FDA '+code+' ' if k[0]=='vilazodone' else k[1])
    if k==('desvenlafaxine','317'): token='Lieberman2008b (Study 317)'
    if token.isdigit():continue
    hits=[s for s in groups if token in str(s)]
    if not hits:continue
    assert len(hits)==1
    s=hits[0]
    ix=[i for ids in groups[s].values() for i in ids]
    pub=type(rows[ix[0]][1])==int
    assert pub==bool(new[k][10])
    present=any(rows[i][2].lower().split()[0]==k[0] for i in ix)
    matches.append((k,s,present,new[k][7],new[k][8]))
assert seen==set(new)
print('matched',len(matches),Counter(r[2:] for r in matches))
print('missing',sorted(seen-{r[0] for r in matches}),'comparator only',[r[0] for r in matches if not r[2]])
def pooled(rs):
    w=sum(1/se**2 for g,se in rs)
    g=sum(g/se**2 for g,se in rs)/w
    return g,g-1.96/sqrt(w),g+1.96/sqrt(w)
pair=[r[6:8] for r in f if r[0]=='desvenlafaxine' and str(r[1]) in ('309','317_DVX')]
paper=[r[2:4] for r in j if r[1]=='309&317']
assert (len(pair),len(paper))==(2,1)
print('309+317',pooled(pair),pooled(paper))
for A,B in [(f,j),(fn,jn)]:
    av={key(r[0],r[1]):r[6] for r in A}
    bv={key(r[0],r[1]):r[2] for r in B if r[2] is not None}
    # Retain FDA trial as unit by attaching the one paper estimate to both
    # protocols for a descriptive mean only. Never use this for precision.
    if A is f:
        combined=bv.pop(('desvenlafaxine','309&317'))
        for i in ('309','317'):bv['desvenlafaxine',i]=combined
    assert set(bv)=={k for k in av if new[k][10]}
    orig,kept,final=mean(av.values()),mean(av[k] for k in bv),mean(bv.values())
    print('trial means',len(av),len(bv),orig,kept,final)
    print('other shifts',mean(bv[k]-av[k] for k in bv if k not in [('desvenlafaxine','309'),('desvenlafaxine','317')]))
assert len(matches)==26 and len(set(r[1] for r in matches))==26
assert {k for k,s,present,*_ in matches if not present}=={
    ('desvenlafaxine','309'),('desvenlafaxine','317'),('vilazodone','244')}
for k,s,present,*_ in matches:
    if not present:
        expected='venlafaxine' if k[0]=='desvenlafaxine' else 'fluoxetine'
        assert set(groups[s])=={expected,'placebo'}
assert pooled(pair)[1]<0<pooled(paper)[1]

"""Audit the support for published urine rankings. See SPECIMEN.md."""
from hashlib import sha256
from urllib.request import urlopen
import xml.etree.ElementTree as E
def grid(t):
    cells={}
    for i,row in enumerate(t.findall('.//tr')):
        j=0
        for c in row:
            if c.tag not in ('td','th'):continue
            while (i,j) in cells:j+=1
            for u in range(i,i+int(c.get('rowspan','1'))):
                for v in range(j,j+int(c.get('colspan','1'))):
                    assert (u,v) not in cells
                    cells[u,v]=' '.join(''.join(c.itertext()).split())
            j+=int(c.get('colspan','1'))
        yield [cells.get((i,k),'') for k in range(max([b for a,b in cells if a==i],default=-1)+1)]

def fetch(id,file,pin):
    data=urlopen(f'https://pmc-oa-opendata.s3.amazonaws.com/PMC{id}.1/{file}',timeout=30).read()
    assert sha256(data).hexdigest()==pin
    return data
def tables(id,pin):
    root=E.fromstring(fetch(id,f'PMC{id}.1.xml',pin))
    return [list(grid(t)) for t in root.findall('.//table-wrap')]
review=tables(12575194,'5db0b2b77bd85e629d55b2ee2d55072fff99b75f786171400e970d5082c03587')
study=tables(9021364,'63d945d8de2659d9160fb75a9b67b4bba8e4ddb1ecef0a8be9e4ed9900d1b1fa')
fetch(9021364,'11010_2022_4431_Fig5_HTML.jpg','445178a7de81558ea0ac4b4794fb258895221f3e79f9c70d26063555056c8152')
a=review[0][2:]
yu={r[9] for r in a if r[0].startswith('Yu 2023')}
assert len(yu)==6 and sum(r[9] in yu for r in a)==6
def pct(x):return int(round(100*float(x.split()[0])))
for tab,count in [(3,5),(4,1)]:
    rows=review[tab-1][1:]
    assert sum(r[0] in yu for r in rows)==count
    clean=[r for r in rows if r[0] not in yu]
    assert max(rows,key=lambda r:pct(r[4]))==max(clean,key=lambda r:pct(r[4]))
    for i,r in enumerate(rows,1):
        if r[0] in yu:
            better=[s[0] for s in clean if all(pct(s[j])>pct(r[j]) for j in (1,2))]
            assert better
            print(tab,i,r[0],better[0])
    print('positions changed',sum(i!=rows.index(r) for i,r in enumerate(clean)))
assert study[0][3][:4]==['Urine','15','15','10']
# Figure 5 A-F. AUC, sensitivity, specificity as fractions.
fig=[(.8978,1,.7333),(.7867,.8,.6),(.5022,.6667,.4667),(.84,.8,.8),
     (.9289,.9333,.8),(.9667,.9333,.9)]
singh=[r for r in a if r[0].startswith('Singh') and r[10]=='Urine']
assert len(singh)==6
for i,(r,metrics) in enumerate(zip(singh,fig,strict=True)):
    assert tuple(map(float,r[11:14]))==metrics
    assert r[9]==['miR-9','miR-34a','miR-203'][i//2]
    assert r[9] not in {s[0] for s in review[2][1:]}
    assert r[9] in {s[0] for s in review[5][1:]}
    tp,fp,fn,tn=map(int,r[14:])
    assert (tp+fn,tn+fp)==(25,[35,10][i%2])
    n=[15,10][i%2]
    print(chr(65+i),r[9],(tp,tn),'implied from source',(round(15*metrics[1]),round(n*metrics[2])))

# Enumerate 2x2 joint tables compatible with the healthy-control comparison.
def joint(n,a,b):
    for both in range(max(0,a+b-n),min(a,b)+1):
        yield both,a-both,b-both,n-a-b+both
cases=list(joint(15,15,14)) # positive tests at the A and E cutoffs
controls=list(joint(15,4,3))
assert len(cases)==1 and len(controls)==4
assert {x[0] for x in controls}==set(range(4))
assert {sum(x[:3]) for x in controls}==set(range(4,8))
print('possible false positives (both, either)',[(x[0],sum(x[:3])) for x in controls])

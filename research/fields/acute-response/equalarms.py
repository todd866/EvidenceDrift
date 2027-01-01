"""Screen V2 of doi:10.17632/83rthbp8ys.2, preserving missing and fractional data."""
from collections import defaultdict
from hashlib import sha256
from io import BytesIO
from pathlib import Path
from sys import argv
from urllib.request import urlopen
from zipfile import ZipFile
from openpyxl import load_workbook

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


from collections import Counter
from math import comb, prod
from fractions import Fraction as F

def probability(ns,t):
    """Uniformly distribute t events over labelled people, conditioning on arm sizes."""
    k=len(ns)
    if not t or t%k: return F(0)
    return F(prod(comb(n,t//k) for n in ns),comb(sum(ns),t))

def report(j,k):
    trials=[]
    for key,g in groups.items():
        ids=[i for seq in g.values() for i in seq]
        if (len(ids)==2)!=(k==2): continue
        if any(type(rows[i][m]) not in (int,float) or int(rows[i][m])!=rows[i][m]
               for i in ids for m in (3,j)): continue
        ns=[int(rows[i][3]) for i in ids]
        xs=[int(rows[i][j]) for i in ids]
        assert all(0<=x<=n for n,x in zip(ns,xs))
        p=probability(ns,sum(xs))
        equal=min(xs)==max(xs)>0
        trials.append((p,equal))
        if k>2 and equal:
            print('match',key,ids,xs,'conditional probability',float(p))
    mass=[1.]
    for p,_ in trials:
        p=float(p)
        mass=[a*(1-p)+b*p for a,b in zip(mass+[0.],[0.]+mass)]
    assert abs(sum(mass)-1)<1e-10
    obs=sum(q for _,q in trials)
    def quantile(z):
        return next(i for i in range(len(mass)) if sum(mass[:i+1])>=z)
    print(raw[2][j],k,len(trials),obs,round(float(sum(p for p,_ in trials)),4),
          quantile(.025),quantile(.975))

assert len(groups)==522
for j in [4,6,11,12]:
    report(j,2)
    report(j,3)

from hashlib import sha256
import pymupdf

# Local public-document checks if a directory is supplied as the second argument.
if len(argv)>2:
    def page(filename,digest,num):
        data=(Path(argv[2])/filename).read_bytes()
        assert sha256(data).hexdigest()==digest
        doc=pymupdf.open(stream=data,filetype='pdf')
        return ' '.join(doc[num-1].get_text().split())
    assert '37 (21.8) 37 (22.0) 74 (21.9) 37 (21.4)' in page('zag.pdf',
        '461d39b818fbbafe00ebdf52013d393c83848827b66fc670667daff16113d78e',6)
    assert 'ungeplant abgebrochen' in page('mir.pdf',
        '10c2ddd8367cf5a071854898bb3e68704f1651b96cbe7ae47a6f883c720f9911',112).split('84062')[1][:120]
    assert '84062 (FDA)' in page('app.pdf',
        '82558eda4410aabb1547556278e321a80866955497a22a1a887b3ec3a12b127b',43)
    assert '84062 (FDA)' in page('swiss.pdf',
        'e2639a6c1b8abdfd177527d726d213b953b043acb06f124f171d627d73ea44c0',235)
    # OCR is noisy. Locate these entries then inspect the original page images.
    fdahash='9f5adbd403bbe4b35d5fd915eef60eff80c5464c1ff8b1f5877c56e4f2f342f3'
    assert '84062' in page('mirf.pdf',fdahash,377)
    assert '003-021' in page('mirf.pdf',fdahash,489)
    print('document checks passed')

# FDA Table 12, transcribed in workbook order (MIR, AMI, placebo).
for i,related,other in [(573,4,5),(574,6,3),(575,1,8)]:
    assert rows[i][12]==related+other
assert [rows[i][4] for i in (578,579,580)]==[13]*3

def mh(a,b,omit):
    num=den=0
    count=0
    for key,g in groups.items():
        if omit and '84062' in str(key): continue
        ids=sum(g.values(),[])
        def arm(drug):
            part=[rows[i] for i in ids if rows[i][2].lower().split()[0]==drug]
            if not part or any(type(r[j]) not in (int,float) for r in part for j in (3,4)):
                return 0,0
            return sum(r[4] for r in part),sum(r[3] for r in part)
        x,n=arm(a)
        y,m=arm(b)
        if not n or not m: continue
        num+=x*(m-y)/(n+m)
        den+=y*(n-x)/(n+m)
        count+=1
    return count,num/den

for a,b in [('mirtazapine','placebo'),('amitriptyline','placebo'),('mirtazapine','amitriptyline')]:
    print(a,b,mh(a,b,False),mh(a,b,True))

"""Run alongside ranktrial.py. Only study 516 changes."""
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
from sys import argv
from hashlib import sha256
from urllib.request import urlopen
import pymupdf
import numpy as np

with redirect_stdout(StringIO()):
    import ranktrial as rt

url='https://www.lundbeck.com/content/dam/lundbeck-com/masters/global-site/pdf/study-synopses/13926A%20-%20Integrated%20CSR%20-%20Synopsis_Redacted.pdf'
pdf=Path(argv[2]).read_bytes() if len(argv)>2 else urlopen(url,timeout=45).read()
assert sha256(pdf).hexdigest()=='73a2f9c67a3af3331ab246fad4ece45ce04d48628bf97c079e3228e4532721e9'
doc=pymupdf.open(stream=pdf,filetype='pdf')
p2,p5=[' '.join(doc[i].get_text().split()) for i in (1,4)]
for t in ['Patients randomised 213 230 443','APTS 211 226 437','(FAS) 209 215 424','(PPS) 180 164 345']:
    assert t in p2
for t in ['Response MADRS 139 67% 132 61%', 'Remission MADRS 90 43% 89 41%', '-1.20 points','-3.03 to 0.63','+2.5 MADRS']:
    assert t in p5
mask=rt.df.studyid==516
assert rt.df.loc[mask,['drug_name','ntotal','responders']].values.tolist()==[['Venlafaxine',230,132],['Vortioxetine',213,139]]
assert not (rt.df.studyid==-1).any()
v=rt.drugs.index('Vortioxetine')
w=rt.drugs.index('Venlafaxine')
k=np.flatnonzero((rt.I==w)&(rt.J==v)).item()
base=rt.preferences(*rt.runs[0],1.25)
def run(n,m,x=139,y=132,skip=-1):
    rt.df.loc[mask,'ntotal']=[m,n]
    rt.df.loc[mask,'responders']=[y,x]
    with redirect_stdout(StringIO()):
        mu,se=rt.fit(skip)
    assert abs(np.exp(-mu[k])-x*(m-y)/(y*(n-x)))<1e-9
    if skip==-1:
        np.testing.assert_allclose(mu[rt.J!=v],rt.runs[0][0][rt.J!=v],atol=1e-10)
    pref=rt.preferences(mu,se,1.25)
    a,p=rt.davidson(pref)
    return (np.exp(-mu[k]),int(np.sum(pref[rt.J==v]<0)),int(np.sum(base!=pref)),rt.drugs[a.argmax()],round(float(p[v]),6))
for skip in [-1,272,279]:
    for n,m in [(213,230),(211,226),(209,215)]:
        print(skip,n,m,run(n,m,skip=skip))

for x in range(5):
    results=[run(213,230,139+x,132+y) for y in range(16)]
    assert set(r[3] for r in results)=={'Vortioxetine','Escitalopram'}
    assert [r[3] for r in results]==['Vortioxetine']*[2,4,5,6,7][x]+['Escitalopram']*(16-[2,4,5,6,7][x])
    print(x,[(i,r[3],r[4]) for i,r in enumerate(results) if i==0 or r[3]!=results[i-1][3]])

nice='https://www.nice.org.uk/guidance/ta367/resources/vortioxetine-for-treating-major-depressive-episodes-pdf-82602733813189'
buf=Path(argv[3]).read_bytes() if len(argv)>3 else urlopen(nice,timeout=45).read()
assert sha256(buf).hexdigest()=='d413d43759303bfe49868b40adb316bfc030a45440c283a3b9cdb6a7f4c05c06'
doc=pymupdf.open(stream=buf,filetype='pdf')
a,b=' '.join(doc[34].get_text().split()).split('Table 15b')
assert 'extremely unstable' in ' '.join(doc[50].get_text().split())
import re
for table in [a,b]:
    def amounts(drug):
        cost,qaly=re.search(drug+r' ([0-9,]+) (\d\.\d{3})',table).groups()
        return np.array([float(cost.replace(',','')),float(qaly)])
    dc,dq=amounts('Vortioxetine')-amounts('Venlafaxine')
    print('cost, QALY, incremental net benefit at 20000',dc,round(dq,3),round(20000*dq-dc))

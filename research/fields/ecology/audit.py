"""Source checks and descriptive reconstructions. Run with a directory of published artifacts."""
from hashlib import sha256
from pathlib import Path
from itertools import product
from statistics import NormalDist
from xml.etree import ElementTree as E
from zipfile import ZipFile
import re, subprocess, sys

root = Path(sys.argv[1])
base = 'https://pmc-oa-opendata.s3.amazonaws.com/'
for line in Path(__file__).with_name('sources.tsv').read_text().splitlines():
    name, digest, url = line.split()
    assert sha256((root/name).read_bytes()).hexdigest() == digest, name

def layout(name):
    return subprocess.check_output(['pdftotext','-layout',str(root/name),'-']).decode()

def rows(name, idx):
    table=E.parse(root/name).findall('.//table-wrap')[idx]
    return [[' '.join(''.join(x.itertext()).split()) for x in tr] for tr in table.findall('.//tr')]

# Example selection is conditional on reduced mobility. Dots are unmarked.
cases={}
for line in layout('sgv.pdf').splitlines():
    match=re.match(r'^\s*(\d+)\s+(.+?)\s+X\s+([.X])\s+([.X])\s+([.X])\s*$',line)
    if match:
        i=int(match[1])
        assert i not in cases
        cases[i]=('Coastal' in match[2],match[3],match[4],match[5])
assert sorted(cases)==list(range(1,35))
for group in [True,False]:
    ids=[i for i,(coast,large,ineq,mgmt) in cases.items() if coast==group]
    print('Coastal label',group,ids,'large/inequality/management',
          [sum(cases[i][k]=='X' for i in ids) for k in (1,2,3)])
print('Oldest starting ranges, rows 8-12',[(i,cases[i]) for i in range(8,13)])

# Equal-area Gaussian mixture as described by Figure 3a. Ages in ka.
ages=[]
for row in rows('eggs.xml',0)[2:15]:
    if row[3]:
        ages.append((row[1],*map(float,row[3].split('±'))))
assert len(ages)==7
print('Burnt sites',ages)
def cdf(x, sites, direction=None):
    total=0
    for _,m,s in sites:
        if direction is None:
            total+=NormalDist(m,s).cdf(x)
        else:
            total+=direction(NormalDist(m+a,s+b).cdf(x)
                             for a,b in product([-.05,.05],repeat=2))
    return total/len(sites)

def quantile(q, sites):
    lo,hi=0.,100.
    for _ in range(60):
        mid=(lo+hi)/2
        if cdf(mid,sites)<q: lo=mid
        else: hi=mid
    return round(mid,4)

print('16/50/84 percentiles',[quantile(q,ages) for q in (.16,.5,.84)])
# At 47.55 ka even the largest possible CDF given independent rounding
# of each mean and SD is below one half. Normal CDF extrema occur at corners.
print('max CDF at 47.55',cdf(47.55,ages,max))
assert cdf(47.55,ages,max)<.5
print('leave one site out',[(a[0],quantile(.5,ages[:i]+ages[i+1:])) for i,a in enumerate(ages)])

def ppt(name):
    with ZipFile(root/name) as z:
        t=E.fromstring(z.read('ppt/slides/slide1.xml'))
    return [[''.join(c.itertext()).strip() for c in r.findall('./{*}tc')] for r in t.findall('.//{*}tr')]

s2=ppt('clam6.pptx')
assert [s2[i][7] for i in (21,22,25)]==['1.44','1.71','1.90']
assert s2[21][6]=='6' and s2[25][6]=='4'
assert '1.576 0.241' in ' '.join(' '.join(x) for x in ppt('clam7.pptx'))
tr=rows('clam.xml',3)
assert tr[-1][4:7]==['−0.48','0.20','0.02*']
print('Tidal-station SE/z/p',tr[-1][4:7],'two-sided z p',2*NormalDist().cdf(-.20),
      'if first two are coefficient and SE',2*NormalDist().cdf(-.48/.20))
print('Growth, all sites with tidal station',tr[3][:4])
assert '0.20 0.02*' in ' '.join(layout('PMC3949788.1.pdf').split())

# No repaired quartiles inferred.
fast=[r for r in rows('marine.xml',3) if r[0].startswith('Glucose0')]
assert len(fast)==2
pdf=' '.join(layout('PMC10632723.1.pdf').split())
for median,iqr in [(fast[0][6],fast[0][7]),(fast[1][1],fast[1][2])]:
    print('Carrier fasting median and IQR',median,iqr)
    assert median+' '+iqr in pdf
    assert float(median.replace('·','.'))>float(iqr.split(', ')[1].replace('·','.'))
for r in rows('marine.xml',2):
    if r[0].startswith('Glucose120') or r[0]=='Mean':print('Diet contrast',r[0],r[1],r[-3:])

"""Audit two psychiatric inpatient reports from PMC open data XML version 1."""
from hashlib import sha256
from pathlib import Path
from xml.etree import ElementTree as ET
from itertools import product
from scipy.stats import fisher_exact, chi2_contingency
import sys

def source(pmc, digest):
    raw=(Path(sys.argv[1])/f'PMC{pmc}.xml').read_bytes()
    if sha256(raw).hexdigest()!=digest:
        raise ValueError(pmc)
    a=ET.fromstring(raw)
    return a,' '.join(' '.join(a.itertext()).split())

pk, prose=source(6734997,'41938e0b1c818bd4b59b96ae5cb63411183e7cebb7b73ac36a660391aa53f539')
_, norway=source(5977498,'b24d4374260f79f0c335edeebb75fa0ab5d1d6255842e1ceae31714615a10ded')
assert '70% of the sample' in prose and 'Both differences were statistically significant' in prose
table=pk.find(".//table-wrap[@id='t2']")
groups={}
for tr in table.iter('tr'):
    cells=[''.join(c.itertext()).strip() for c in tr]
    if len(cells)==1:
        group=cells[0]
        groups[group]=[]
    elif cells[1][:1].isdigit():
        groups[group].append(tuple(int(x.split()[0]) for x in cells[1:3]))
assert len(groups)==7
for group,rows in groups.items():
    totals=tuple(map(sum,zip(*rows)))
    print(group,totals)
    assert totals==(33,54)
assert groups['Nature of admission']==[(6,47),(27,7)]
assert [h for h in range(88) if 2*abs(100*h-70*87)<=87]==[61]

# Test all smaller denominators and an extra half-point of tolerance on percentages.
def pairs(maxn,p):
    return [(k,n-k) for n in range(1,maxn+1) for k in range(n+1)
            if abs(100*k-p*n)<=n]
assert '44% of involuntary and 41% of voluntary' in prose
tests=[(chi2_contingency([a,b],correction=False)[1],fisher_exact([a,b])[1])
       for a,b in product(pairs(34,44),pairs(53,41))]
print('PES possible tables',len(tests),'minimum Pearson and Fisher p',list(map(min,zip(*tests))))
assert min(map(min,tests))>.05

assert '96 adolescent inpatients' in norway and '33 of the patients (34.4%)' in norway
assert '73.7' in norway and '24.7%' in norway
# Enumerate all two-by-two tables with both conditional percentages, total N and high N.
solutions=[(x,n-x,33-x,96-n-33+x) for n in range(1,96) for x in range(34)
           if x<=n and 33-x<=96-n and 2*abs(1000*x-737*n)<=n
           and 2*abs(1000*(33-x)-247*(96-n))<=96-n]
assert solutions==[(14,5,19,58)]
print('Norway formal high/low, other high/low',solutions)

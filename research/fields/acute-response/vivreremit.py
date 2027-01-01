"""VIVRE supplementary tables 1–3. Python, PyMuPDF and curl."""
from fractions import Fraction as F
from hashlib import sha256
from itertools import product
import json
from pathlib import Path
from subprocess import check_output
import sys
import pymupdf

def fetch(name,url):
    if sys.argv[1:]:
        return (Path(sys.argv[1])/name).read_bytes()
    return check_output(['curl','-fsSL','--max-time','45',url])

p = json.loads(fetch('vivre.json','https://clinicaltrials.gov/api/v2/studies/NCT04448431'))['protocolSection']
assert p['statusModule']['lastUpdateSubmitDate']=='2022-02-11'
labels = [r['measure'] for r in p['outcomesModule']['secondaryOutcomes']]
assert [s for s in labels if 'emission' in s]==['Remission (defined as a MADRS total score =<10)']
assert 'Change in Clinical Global Impression - Severity of Illness (CGI-S) score' in labels
doc = fetch('vivrem.pdf','https://www.psychiatrist.com/wp-content/uploads/2023/05/23m14780-SM.pdf')
assert sha256(doc).hexdigest()=='85f441b97b4704234bc19235df02626fd2bb3313ff78bd99143288d272bdd93b'
with pymupdf.open(stream=doc,filetype='pdf') as pdf:
    for i,n in enumerate([310,309,295],1):
        t = ' '.join(pdf[i].get_text().split())
        assert f'Vortioxetine (n = {n}) Desvenlafaxine (n = {286 if i==3 else 293})' in t
assert 'CGI-S (score ≤ 2) 96 (32.5) 71 (24.8) 1.48 (1.03 to 2.15) .034' in t
assert 'MADRS (score ≤ 10) 53 (18.0) 58 (20.3) 0.86 (0.57 to 1.31) .485' in t

csr = fetch('vivcsr.pdf','https://www.lundbeck.com/content/dam/lundbeck-com/masters/global-site/pdf/study-synopses/18498A%20-%20Integrated%20CSR%20-%20Synopsis%20-%20Redacted.pdf')
assert sha256(csr).hexdigest()=='5bee809aaabe6ab2a13334e3f04c5e14f4db90a06b748f44ee8c01d27ddcb139'
with pymupdf.open(stream=csr,filetype='pdf') as pdf:
    assert 'remission (defined as a MADRS total score ≤10)' in ' '.join(pdf[1].get_text().split())
    assert 'All-patients-randomized Set (APRS) 312 293 605' in ' '.join(pdf[4].get_text().split())
# Page 6 of the synopsis is image-based and was read manually.
def pp(x):
    return round(100*float(x),4)

g,s = F(96,295)-F(71,286),F(53,295)-F(58,286)
print('observed global, symptom, gap (pp)',pp(g),pp(s),pp(g-s))
for v,min_gap in [(309,2317),(310,2004),(312,1378)]:
    d=293
    mv,md = v-295,d-286
    print('minimum global yes, measured symptom no by arm',96-53-mv,71-58-md)
    def numerators(a,b):
        return [(a+i)*d-(b+j)*v for i,j in product(range(mv+1),range(md+1))]
    glob,sym = numerators(96,71),numerators(53,58)
    gaps = [x-y for x,y in product(glob,sym)]
    assert min(gaps)==min_gap
    for name,values in [('global',glob),('symptom',sym),('gap',gaps)]:
        print(v,d,name,len(values),pp(F(min(values),v*d)),pp(F(max(values),v*d)))

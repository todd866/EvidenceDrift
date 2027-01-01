"""SOLUTION joint outcomes. Python, curl and PyMuPDF. No individual records."""
from hashlib import sha256
from itertools import product
import json
from math import erfc,sqrt
from subprocess import check_output
import pymupdf

def get(url):
    return check_output(['curl','-fsSL','--max-time','45','--retry','2',url])

pdf=get('https://www.lundbeck.com/content/dam/lundbeck-com/masters/global-site/pdf/study-synopses/13926A%20-%20Integrated%20CSR%20-%20Synopsis_Redacted.pdf')
assert sha256(pdf).hexdigest()=='73a2f9c67a3af3331ab246fad4ece45ce04d48628bf97c079e3228e4532721e9'
with pymupdf.open(stream=pdf,filetype='pdf') as doc:
    t=[' '.join(p.get_text().split()) for p in doc]
assert 'APTS 211 226 437 Full-analysis set (FAS) 209 215 424' in t[1]
assert 'Response MADRS 139 67% 132 61%' in t[4]
assert 'Patients with TEAEs 128 60.7 157 69.5' in t[5]
r=json.loads(get('https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:31990207%20AND%20SRC:MED&format=json&resultType=core'))['resultList']['result'][0]
assert all(x in r['abstractText'] for x in ['NCT01571453','28.9%','19.9%','28.0%','23.5%','.028','.281','1954','700'])

def possible(nmax,a,b):
    # Include ties at either rounding boundary.
    def hits(n,target):
        return [x for x in range(n+1) if 2*abs(1000*x-target*n)<=n]
    return [(n,i,j) for n in range(1,nmax+1) for i in hits(n,a) for j in hits(n,b)]

def pval(a,n,b,m):
    p=(a+b)/(n+m)
    return erfc(abs(a/n-b/m)/sqrt(2*p*(1-p)*(1/n+1/m)))

fits=[]
for (n,a,c),(m,b,d) in product(possible(213,289,280),possible(230,199,235)):
    p,q=pval(a,n,b,m),pval(c,n,d,m)
    print('candidate',n,m,p,q)
    if (n,m) in [(213,230),(211,226),(209,215)]:
        fits.append((n,a,c,m,b,d))
        print('Pearson',p,q)
print('named sets fitting both percentages in each arm',fits)
assert fits==[(211,61,59,226,45,53)]
n,a,c,m,b,d=fits[0]
for label,x,y in [('response',139,132),('event free',83,69),('response without event',a,b),('response and function',c,d)]:
    delta=x/n-y/m
    print(label,'pp',round(100*delta,4),'cost per extra success',round((1954-700)/delta))
# Symmetric product identity for P(no event) * P(response | no event).
e,f=(n-128)/n,(m-157)/m
u,v=a/(n-128),b/(m-157)
x,y=(e-f)*(u+v)/2,(u-v)*(e+f)/2
assert abs(x+y-(a/n-b/m))<1e-12
print('pp components',100*x,100*y,'event-free share',x/(x+y))
def overlap(r,s,t):
    return range(max(0,s+t-r),min(s,t)+1)
gaps=[i/n-j/m for i,j in product(overlap(139,a,c),overlap(132,b,d))]
print('three-way gap pp',100*min(gaps),100*max(gaps),'count pairs',len(gaps))
assert len(gaps)==2760

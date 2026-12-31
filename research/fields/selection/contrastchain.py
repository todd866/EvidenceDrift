"""Check which comparator generated each aspirin statistic, conditional on simple counts."""
from response_check import fits, matches, n, pct, root
from scipy.stats import chi2_contingency, chi2
from scipy.optimize import minimize
import numpy as np
import xml.etree.ElementTree as ET
import hashlib
def source(file,digest):
    b=(root/file).read_bytes()
    assert hashlib.sha256(b).hexdigest()==digest
    return ' '.join(''.join(ET.fromstring(b).itertext()).split())
original=source('PMC5802452.xml','db8bf91c71f256384f0336d4e1ea875c5cca725ad88a43de89c279c896787d8e')
later=source('PMC13763717.xml','239e017b8d7bae37ef37ed9e0f3f9b946e53b5a1779513a27aef81e8b82d5f87')
assert 'M + A and A + P vs. M + P and P + P) was 4.2' in original
assert 'M + A and A + P vs. the P + P comparison was 4.0' in original
assert 'OR = 3.7; p = 0.019; NNT = 4.0' in later
def candidates(i):
    return [(x,d) for d in range(1,n[i]+1) for x in range(d+1) if fits(x,d,pct[i])]
def llr(x,a,y,b):
    return chi2_contingency([[x,a-x],[y,b-y]],correction=False,lambda_='log-likelihood')[0]
x,d,y,e=matches[0][:4]
choices=[]
for u,a in candidates('OG003'):
    for v,b in candidates('OG002'):
        if round(llr(x+u,d+a,y+v,e+b),2)==5.52:
            choices.append((u,a,v,b))
print('aspirin only and minocycline only',choices)
assert choices==[(8,16,4,16)]
u,a,v,b=choices[0]
print('pooled OR, p, NNT', (x+u)*(e+b-y-v)/(y+v)/(d+a-x-u),
      chi2.sf(llr(x+u,d+a,y+v,e+b),1),1/((x+u)/(d+a)-(y+v)/(e+b)))
print('aspirin only vs placebo OR',u*(e-y)/y/(a-u))
print('both aspirin arms vs placebo NNT',1/((x+u)/(d+a)-y/e))
# Sequential tests under aspirin-first coding. Hold out minocycline and interaction.
def check(success,total):
    z=np.array(success)
    size=np.array(total)
    X=np.array([[1,0,0,0],[1,1,0,0],[1,0,1,0],[1,1,1,1]])
    def fit(k):
        def loss(beta):
            eta=X[:,:k]@beta
            return (size*np.logaddexp(0,eta)-z*eta).sum()
        return minimize(loss,np.zeros(k)).fun
    stats=-2*np.diff([fit(k) for k in range(1,5)])
    print('sequential deviance',stats,'p',chi2.sf(stats,1))
    return stats
assert np.allclose(check([y,u,v,x],[e,a,b,d]),[5.52,.01,.19],atol=.005)
# Complete the eight response statuses hypothetically, retaining the old numerators.
from itertools import product
gaps=[]
for i,j in product(range(7),range(3)):
    g=llr(20+i,49,10+j,46)
    gaps.append((i,j,chi2.sf(g,1),(20+i)/49-(10+j)/46))
print('completion grid',len(gaps),sum(r[2]<.05 for r in gaps),gaps[:3],
      min(r[3] for r in gaps),max(r[3] for r in gaps))

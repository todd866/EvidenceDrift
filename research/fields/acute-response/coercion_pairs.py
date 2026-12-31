"""Two independent abstracts. No joint sample or inferred patient records."""
from hashlib import sha256
from urllib.request import urlopen
import xml.etree.ElementTree as ET

def source(pmc, digest):
    raw = urlopen(f'https://pmc-oa-opendata.s3.amazonaws.com/PMC{pmc}.1/PMC{pmc}.1.xml',
                  timeout=25).read()
    assert sha256(raw).hexdigest() == digest
    return ' '.join(''.join(p.itertext()) for p in ET.fromstring(raw).iter('p'))

eu = source(3332922,'bd50610376e95ef6a9e7c1c2bf7bf38264b450fb1fc29b16b68473abdae67d57')
assert 'on the MPCS ranged from 77 to 98%' in eu and 'on the CL from 53 to 98%' in eu
nord = source(3332813,'6af538819ec3f8600900353f5981aecc31cb98860d2f2ff33ae854006146905f')
assert '928 patients' in nord and 'Kappa 0,404' in nord
for rate in [100,95,90,85,80]:
    print('minimum completion %, guaranteed discordance %',rate,max(0,123*rate-10000)/100)

# Sensitivity only. Suppose all 928 contributed to an unweighted binary
# Cohen kappa rounded half up. D = observed discordant count.
# E = n * expected discordant count under marginal independence.
# 807/2000 <= 1-D*n/E < 809/2000. For fixed margins the parity
# constraint and bounds on D are necessary and sufficient.
def tables(n):
    for a in range(n+1):
        for b in range(a+1):
            e = n*(a+b)-2*a*b
            if not e:
                continue
            lo = max(a-b,1191*e//(2000*n)+1)
            hi = min(a+b,2*n-a-b,1193*e//(2000*n))
            for d in range(lo+(a+b-lo)%2,hi+1,2):
                both = (a+b-d)//2
                cells = both,a-both,b-both,n-both-d
                assert min(cells)>=0 and sum(cells)==n
                assert 807*e <= 2000*(e-d*n) < 809*e
                yield d,cells
def extremes(n):
    seq = list(tables(n))
    print('n, possibilities up to instrument swap, extrema',n,len(seq),min(seq),max(seq))
    return min(seq)[0],max(seq)[0]
extremes(928)

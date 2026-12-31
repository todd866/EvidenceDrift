"""External contrasts for STRATIFIED.md. All differences favour intensity if positive."""
from pathlib import Path
from statistics import NormalDist
from math import hypot, sqrt
from hashlib import sha256
import sys
import xml.etree.ElementTree as ET

raw=Path(sys.argv[1]).read_bytes()
assert sha256(raw).hexdigest()=='28517e2da081a3fef566f965524c469d00306ba98431dbc6efee975d59c9d86b'
a=ET.fromstring(raw)
s=' '.join(''.join(a.itertext()).split())
for fragment in ('Stepped Care (157)tCBT (155)','56 (36%) for stepped care; 56 (36%) for tCBT',
                 '5.26 (SD=3.08) hours','10.16 (SD=4.01) hours','36 participants (23%) who stepped up'):
    assert fragment in s,fragment
z=NormalDist().inv_cdf(.975)
def wilson(y,n):
    p=y/n
    center=(p+z*z/(2*n))/(1+z*z/n)
    r=z*sqrt(p*(1-p)/n+z*z/(4*n*n))/(1+z*z/n)
    return p,center-r,center+r
p,l,u=wilson(56,155)
q,m,v=wilson(56,157)
lo=p-q-hypot(p-l,v-q)
hi=p-q+hypot(u-p,q-m)
print('Newcombe difference and CI',p-q,lo,hi)
# Conditional scenario only. No randomised comparison of treatment receipt.
delta=1-36/157
print('policy scenario for common benefit',delta*.16658076899654228)
print('policy interval scaled by fixed pathway contrast',lo/delta,hi/delta)
# Cuijpers et al. Table 1. Sign reversed so positive favours individual CBT.
N=NormalDist()
print('maximum absolute threshold shift, signed')
for effect in (-.31,.12,.54):
    print(effect,2*N.cdf(effect/2)-1)
print('minimum normal shift',2*N.inv_cdf((1+.16658076899654228)/2))

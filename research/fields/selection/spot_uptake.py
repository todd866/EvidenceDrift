"""Simon et al. JAMA 2022, Table 2 and first recorded events.
Descriptive ratios and a sensitivity model for a binary record, not the Cox model.
"""
from fractions import Fraction as F
for name,n,ever,m3,m6,m9 in [('skills',6227,2416,767,268,117),
                            ('care',6230,1927,1612,1392,1049)]:
    print(name,'per cent of arm', [round(100*x/n,3) for x in (ever,m3,m6,m9)],
          'per cent of ever', [round(100*x/ever,3) for x in (m3,m6,m9)])
p=F(2416,6227)
r=F(162,6187)
d=F(206,6227)-r
print('crude difference, pp',float(100*d),'zero crossing, pp',float(100*d/(1-p)))
print('expected control events standardized to skills N',float(6227*r))
assert 163 < 6227*r < 164
# Illustrative split of 206 events, held fixed across both constructions.
engaged,other=F(100,2416),F(106,3811)
for b in (F(0),F(15,1000)):
    a=(d-(1-p)*b)/p
    e0,n0=engaged-a,other-b
    assert 0<=e0<=1 and 0<=n0<=1 and p*e0+(1-p)*n0==r
    print('effects pp, controls %',*[round(float(100*x),5) for x in (a,b,e0,n0)])

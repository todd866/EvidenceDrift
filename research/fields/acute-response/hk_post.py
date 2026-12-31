"""Leung trial. Aggregate data from the Hong Kong FHS flowchart and validation table."""
from fractions import Fraction as F
from itertools import product

def bounds(n,i,ni,c,nc):
    gaps = [c+y-i-x for x,y in product(range(n-ni+1),range(n-nc+1))]
    return min(gaps), max(gaps)

assert bounds(231,30,215,51,215) == (5,37)
assert bounds(231,34,166,31,167) == (-68,61)
print('observed control minus intervention, percentage points',
      100*(51-30)/215, 100*(31/167-34/166))
ppv = F(44,100)
print('screen NNS and PPV-only conversion', 231/21, 231/(21*ppv))
for rc,ri in [(0,0),(3,3),(3,8)]:
    gap = (51-30)*ppv + F(164*rc-185*ri,100)
    print('negative rates %',rc,ri,'expected gap',float(gap),'per 231 if missing cancel',float(gap/231))
    if rc == ri:
        print('implied NNS',float(231/gap))
    assert (gap>0) == (ri<8)
print('break-even intervention % when control is 3%',float(F(21*44+164*3,185)))
for sp in [86,87]:
    j = F(82+sp-100,100)
    risks = [(F(x,215)-F(100-sp,100))/j for x in (30,51)]
    assert (risks[0]<0) == (sp==86)
    print('fixed sensitivity 82%, specificity',sp,'respondent risks',list(map(float,risks)))
    if min(risks)>=0:
        assert risks[1]-risks[0] == F(21,215)/j
        print('NNS with equal missing contributions',float(F(231,21)*j))

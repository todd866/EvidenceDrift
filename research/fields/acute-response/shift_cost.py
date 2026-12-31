"""NG225 evidence review J, pp. 54, 86–89, 92–94 and SHIFT tables 98–100."""
from math import hypot,sqrt
from fractions import Fraction as F

# Family therapy, five years. Hypothetical recovery holding increment fixed.
print('NICE arm difference',11564-11030,'SHIFT implied comparator',11563.70-1262.13)
assert 11564-11030+1 < 1262-.5
for x,y in [(11092.43,8111.12),(.623,.698)]:
    print('Monte Carlo half-width if independent',1.96*hypot(x,y)/sqrt(30000))

# DBT-A. Sensitivity-analysis means from beta parameters and gamma shape * scale.
for a,b in [(2701.42,675.36),(1433.02,452.53)]:
    print('beta mean', a/(a+b))
print('non-repeat cost from gamma',25*32.96)
q=F(1799,268601)
assert F(5,1000)<q<F(15,1000)
print('implied QALY',float(q))
for k in [20000,30000]:
    print('threshold',k,'implied net benefit',float(k*q-1799),
          'best rounded incremental row bound',k*.015-1798.5,
          'break-even QALYs',1799/k)
print('six-month illustrative utility contrast only')
for delta in [.26,.04,-.04,.08]:
    print(delta,.142*(1-.69)*.5*delta)

"""CORE Table 2. Enumerate feasible unique-person counts, never episodes."""
from itertools import product
from fractions import Fraction as F
for x,y in product(range(84),range(65)):
    diff=F(83-x,216)-F(64-y,218)
    assert (diff<0)==(x-y>=20)
    assert (diff==0)==(x==83 and y==64)
print('acute-only bounds, control minus programme, pp',-100*64/218,100*83/216)
for x,y in [(30,11),(31,11)]:
    print('nonward only',x,y,'ward',83-x,64-y,'pp',100*((83-x)/216-(64-y)/218))
thresholds=set()
for a,b in product(range(5),range(4)):
    threshold=83+a-(64+b)+1
    thresholds.add(threshold)
    for x,y in product(range(84+a),range(65+b)):
        assert ((83+a-x)*221 < (64+b-y)*220)==(x-y>=threshold)
print('full-arm reversal thresholds',sorted(thresholds))

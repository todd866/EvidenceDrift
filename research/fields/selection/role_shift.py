"""Bounds for the available-domain average in PCC.14m01753. No patient data."""
from itertools import product
from fractions import Fraction

# Figure 1 footnotes a and b. Role inclusion differs by domain.
# Values by arm: work, social, family, available-domain average.
for arm, (work, social, family, avg) in {
    "placebo": (744,832,832,806), "active": (1055,1178,1178,1129)
}.items():
    print(arm, "minimum social outside work", social-work,
          "minimum social outside average", social-avg,
          "minimum average outside work", avg-work)

# Social + family span 0..20. Work absent or an integer from 0..10.
states = [(s,w,Fraction(s,2) if w is None else Fraction(s+w,3))
          for s,w in product(range(21), [None,*range(11)])]
assert len(states) == 252
for label, score in [('exact', lambda x:x), ('nearest half up', lambda x:int(x+Fraction(1,2)))]:
    for high,low in [(4,3),(7,6),(7,3)]:
        shifts = [(s-t,s,w,t,v) for s,w,x in states if score(x)>=high
                  for t,v,y in states if score(y)<=low]
        availability = [r for r in shifts if r[0]==0 and (r[2] is None) != (r[4] is None)]
        print(label,high,low,'minimum social + family improvement',min(r[0] for r in shifts),
              'availability alone possible', bool(availability))
        if (high,low)==(7,3):
            assert not availability
            assert min(r[0] for r in shifts) == (2 if label=='exact' else 0)
        else:
            assert availability

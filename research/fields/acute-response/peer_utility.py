"""CORE Table 3 and separate regression results, ENRICH Tables 15-17."""
from fractions import Fraction as F
from itertools import product
# Trapezoid with straight line between months 4 and 18, evaluated at 12.
w0,w4,w18=F(1,6), F(1,6)+F(1,3)*(1+F(3,7)), F(1,3)*F(4,7)
assert (w0,w4,w18)==(F(7,42),F(27,42),F(8,42))
# Perturb programme missing follow-up utilities only. No deaths in that arm.
a,b=w4*F(48,221),w18*F(99,221)
q=F(11,1000)
base=20000*q+261
for name,w in [('4',a),('18',b),('both',a+b)]:
    print(name,'weight',float(w),'health break',float(q/w),
          'money break',float(base/(20000*w)))
for d in [0,5,10,11,15]:
    print(d,'hundredths',float(base-20000*(a+b)*F(d,100)))
# Half a last printed unit on both favourable cost and health inputs.
for k in [20000,30000,13000]:
    r=[h/10000+s/(10*k) for h,s in product([25,35],[20655,20665])]
    print(k,'net QALYs range',min(r),max(r))
print('ENRICH savings proportion',2066/(2066+60),'trim sensitivity',1-549/2631)
# Nominal symmetric loading, treating all printed missing slots as adjustable.
# This is an upper exposure calculation, not a recoding of death.
control=w4*F(51,220)+w18*F(96,220)
print('nominal control loading',float(control),'symmetric 0.10 shift in GBP',
      float(2000*(control-a-b)))
# If at most four deaths account for any missing slots at either time:
print('lower symmetric GBP shift',float(2000*(control-(w4+w18)*F(4,220)-a-b)))

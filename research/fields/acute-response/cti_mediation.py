"""PMC3966976 Results, coefficient magnitudes. Not a causal decomposition."""
from fractions import Fraction as F
from math import exp
print('indirect, residual %',100*60/124,100*64/124)
lo,hi=1-F(645,1235),1-F(635,1245)
assert hi<F(1,2)
print('rounding bounds %',float(100*lo),float(100*hi))
print('odds ratios for printed logits',exp(-1.24),exp(-.64))
# Exact probability factorisations given random assignment. No trial rows.
for high,r,high_given_r,high_given_no in [
    (F(40,100),F(28,100),F(4,28),F(36,72)),
    (F(70,100),F(19,100),F(7,19),F(63,81))]:
    forward=(high/10,high*9/10,(1-high)*4/10,(1-high)*6/10)
    reverse=(r*high_given_r,(1-r)*high_given_no,r*(1-high_given_r),(1-r)*(1-high_given_no))
    assert forward==reverse and sum(forward)==1
    print('synthetic cells per hundred',*[int(100*x) for x in forward])

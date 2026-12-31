"""CORE Lancet Table 2 and Frontiers 2023 Tables 2, 4, 5. Aggregate only."""
from fractions import Fraction as F
from itertools import product
from math import ceil
from scipy.stats import norm
p, q = F(64,218), F(83,216)
print('net per 100, reciprocal, rounded up',float(100*(q-p)),float(1/(q-p)),ceil(1/(q-p)))
print('prevented bounds',float(q-p),float(min(q,1-p)),'induced bounds',0,float(min(p,1-q)))
rd = [F(83+j,220)-F(64+i,221) for i,j in product(range(4),range(5))]
print('all missing outcome completions',float(min(rd)),float(max(rd)))
# Equal-variance normal shift, purely illustrative, half an SD.
for cutoff in (0,2):
    print('hypothetical cutoff',cutoff,'risk difference',norm.cdf(cutoff)-norm.cdf(cutoff-.5))
# Table 4 counts and 12-month service costs. Constant delivery cost scenario.
a,b=107,114
c,d=116,104
u,v,w,x=1122+1888,6067+2861,2589+2212,5624+2993
fee=537
treated=F(a*u+b*v,a+b)
control=F(c*w+d*x,c+d)
print('observed mixes',float(treated),float(control),float(treated+fee-control))
print('fee implied if additive',float(6586-treated))
print('incomplete shares of acute spend',114*6067/(107*1122+114*6067),104*5624/(116*2589+104*5624))
complete, incomplete=u-w+fee,v-x+fee
assert (complete,incomplete)==(-1254,848)
print('common incomplete fraction breaking even',float(F(-complete,incomplete-complete)))
print('common trial mix',float(F(223*complete+218*incomplete,441)))

"""Dennis et al., BMJ a3064. Endpoint contrasts among paired week-12 respondents."""
from itertools import product
from math import sqrt, exp, log, erfc
from fractions import Fraction as F

# n, screen-positive, interview-positive
peer, control = (297,40,14), (315,78,23)

def paired(row,x):
    n,a,b = row
    both, only_a, only_b, neither = x, a-x, b-x, n-a-b+x
    assert min(both,only_a,only_b,neither) >= 0
    d = only_a+only_b
    # Variance of mean signed gap via unbiased within-arm sample variance.
    va = (d-F((a-b)**2,n))/(n*(n-1))
    # Plug-in multinomial covariance for log ratio, no n/(n-1) correction.
    vl = F(d,a*b)
    assert vl == F(n-a,n*a)+F(n-b,n*b)-2*(F(x,a*b)-F(1,n))
    return va, vl

gap = F(78-23,315)-F(40-14,297)
ratio = F(40*23,78*14)
v = []
for i,c in product(range(15),range(24)):
    p,q = paired(peer,i),paired(control,c)
    v.append((p[0]+q[0],p[1]+q[1]))
assert len(v)==360
for k,signal in enumerate((float(gap),log(ratio))):
    transform = exp if k else lambda x: 100*x
    for pair in (v[0],v[-1]):
        var = pair[k]
        assert var == (max if pair==v[0] else min)(u[k] for u in v)
        se = sqrt(var)
        lo, hi = signal-1.96*se,signal+1.96*se
        print(k, 'estimate, limits, two-sided p', *map(transform,(signal,lo,hi)),
              erfc(abs(signal)/se/sqrt(2)))
        assert (lo>0 if k==0 else lo<0<hi)
print('peer variance multiplier to touch zero, worst overlap',
      ((float(gap)/1.96)**2-float(paired(control,0)[0]))/float(paired(peer,0)[0]))
limits = [(F(55+c,352)-F(26+i,349),abs(i)+abs(c))
          for c in range(-37,38) for i in range(-52,53)]
print('full arm gap bounds, pp', float(min(limits)[0]*100),float(max(limits)[0]*100))
assert min(k for d,k in limits if d<=0)==29
# Exact decomposition using the interview relative effect as the benchmark.
s0, s1 = F(78,315), F(40,297)
b0, b1 = F(23,315), F(14,297)
baseline = (s0-b0)*(1-b1/b0)
remaining = s0*(b1/b0-s1/s0)
assert baseline+remaining == gap
print('baseline frequency and residual, pp',float(100*baseline),float(100*remaining))
print('using screen RR as benchmark instead',float(100*(s0-b0)*(1-s1/s0)))

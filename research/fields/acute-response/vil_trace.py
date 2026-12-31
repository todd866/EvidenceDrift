"""Thase et al, Figure 1a and Table 5. Public aggregate counts only."""
from math import sqrt, exp
from scipy.stats import fisher_exact


def recover(n, tenths):
    # Nearest tenth of a percent, ties rounded up.
    k, = [i for i in range(n+1) if (2000*i+n)//(2*n) == tenths]
    return k, n-k


def contrast(a, b):
    x, y = a
    z, w = b
    ratio = x*w/(y*z)
    var = sum(1/k for k in (x, y, z, w))
    print(a, b, 'OR', ratio, 'Fisher two-sided', fisher_exact([a, b])[1])
    return ratio, var


for diagnosis, arms in {
    'MDD': [(80,388,685,232), (122,270,934,190)],
    'GAD': [(79,76,539,104), (105,86,741,82)]
}.items():
    print(diagnosis, 'young vs older, placebo then drug')
    (p, vp), (d, vd) = [contrast(recover(n,a), recover(m,b)) for n,a,m,b in arms]
    print('ratio of ORs and Wald interval', d/p,
          [d/p*exp(i*sqrt(vp+vd)) for i in (-1.96,1.96)])
for x,n,y,m in [(69,187,54,164),(17,38,7,24)]:
    print('Table 5, difference in points', 100*(x/n-y/m))
    contrast((x,n-x),(y,m-y))

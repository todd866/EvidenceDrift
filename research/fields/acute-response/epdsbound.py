"""Exact rational certificate. The displayed geometric ceilings alone use floats."""
from fractions import Fraction as F
from math import exp, log


def log_upper(x):
    # log x = 2 atanh(z). Bound the omitted absolute tail geometrically.
    z = (x-1)/(x+1)
    assert abs(z) < 1
    return 2*(sum(z**k/k for k in range(1, 40, 2))
              + abs(z)**41/(41*(1-z*z)))


def certificate(c, m='14.27', sd='12.48', limit=30):
    # A common offset c before taking logs, subtracted after exponentiation.
    target = F('9.8') + c
    # Even using lower rounding endpoints, the pooled shifted GM exceeds target.
    assert (F('10.25')+c)**23 * (F('9.45')+c)**21 > target**44
    a = F('4.6')
    b = F(limit)
    # Quadratic Hermite interpolant to log((x+c)/target) at a,a,b.
    # Rounding log ordinates upward raises the interpolant on [0,b]
    # since the weight on the endpoint is ((x-a)/(b-a))^2 in [0,1].
    u = log_upper((a+c)/target)
    v = log_upper((b+c)/target)
    slope = 1/(a+c)
    curve = (v-u-slope*(b-a))/(b-a)**2
    assert curve < 0
    hi = F(m)+F('.005')
    assert slope+2*curve*(hi-a) > 0
    var_min = F(43, 44)*(F(sd)-F('.005'))**2
    upper = u + slope*(hi-a) + curve*((hi-a)**2+var_min)
    return upper


def ceiling(mean, sd, n, c):
    # Two-point distribution matching the nominal moments on [0,30].
    a = mean-(n-1)/n*sd**2/(30-mean)
    p = (mean-a)/(30-a)
    return exp((1-p)*log(a+c)+p*log(30+c))-c


if __name__ == '__main__':
    for c in (0, 1):
        delta = certificate(c)
        assert delta < 0
        print('offset', c, 'upper log ratio', float(delta))
        for name, n1, g1, n2, g2, m, sd in [
                ('placebo', 23, 10.3, 21, 9.5, 14.27, 12.48),
                ('fluoxetine', 22, 7.1, 21, 7.5, 9.06, 6.83)]:
            gm = exp((n1*log(g1+c)+n2*log(g2+c))/(n1+n2))-c
            bound = ceiling(m, sd, n1+n2, c)
            print(name, 'GM', gm, 'ceiling', bound)
            assert (gm > bound) == (name == 'placebo')
        # The same one-sided certificate must not reject a smaller SD.
        assert certificate(c, sd='10') > 0
        # Illustrative change to one input only, keeping both means fixed.
        from scaleswitch import B, W, pool
        lo, hi = 0., 14.
        target_gm = exp((23*log(10.3+c)+21*log(9.5+c))/44)-c
        for _ in range(55):
            mid = (lo+hi)/2
            if ceiling(14.27, mid, 44, c) > target_gm:
                lo = mid
            else:
                hi = mid
        print('boundary SD', lo, 'pooled', pool([(9.06, 6.83, 43, 14.27, lo, 44), B, W])[:3])

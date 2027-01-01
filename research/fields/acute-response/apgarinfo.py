"""Arnison Tables 2 and 4. Conditional one-exposed-per-set Wald diagnostics."""
from fractions import Fraction as F
from math import exp, log, sqrt, erfc, factorial, lcm

def exp_lower(x):
    assert x > 0
    return sum(x**j/factorial(j) for j in range(9))


def sparse():
    # Outward rounding of lower and upper confidence limits.
    ratio = F('8.555')/F('1.575')
    assert ratio < exp_lower(F('1.70'))
    info_min = (F('3.92')/F('1.70'))**2
    assert info_min > F(17,4)
    assert exp_lower(F('1.31')) > F('3.685')
    print('information required above', float(info_min), 'maximum', 17/4)
    print('Wald p lower bound', erfc(1.31*sqrt(17/8)))
    print('minimum informative sets', int(4*info_min)+1)


def response():
    # Search for one feasible histogram fitting ALL printed response results.
    # n[k] counts sets with k nonresponders. 14 exposed and 75 control failures.
    def weights(r):
        values = [F(k)/(k+(5-k)*r) for k in range(6)]
        den = lcm(*(x.denominator for x in values))
        return [int(x*den) for x in values], 14*den

    bounds = [weights(F(x)) for x in ('1.605', '1.615')]
    for e in range(15):
        for d in range((89-5*e)//4+1):
            for c in range((89-5*e-4*d)//3+1):
                left = 89-5*e-4*d-3*c
                for b in range(left//2+1):
                    a = left-2*b
                    z = 54-a-b-c-d-e
                    if z < 0 or 54-z < 14:
                        continue
                    hist = (z,a,b,c,d,e)
                    low, high = (sum(x*y for x,y in zip(hist,w))-v for w,v in bounds)
                    if low < 0 or high > 0:
                        continue
                    lo, hi = 1.605, 1.615
                    for _ in range(45):
                        r = (lo+hi)/2
                        q = [k/(k+(5-k)*r) for k in range(6)]
                        if sum(x*y for x,y in zip(hist,q)) > 14:
                            lo = r
                        else:
                            hi = r
                    info = sum(x*y*(1-y) for x,y in zip(hist,q))
                    result = (r, r*exp(-1.96/sqrt(info)), r*exp(1.96/sqrt(info)),
                              erfc(log(r)*sqrt(info/2)))
                    if tuple(round(x,2) for x in result) == (1.61,.79,3.27,.19):
                        return hist, result
    raise ValueError('No matching response example')


if __name__ == '__main__':
    sparse()
    print('response witness', response())

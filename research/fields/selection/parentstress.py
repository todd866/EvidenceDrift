"""TRIPPD Table 3 vs USPSTF Appendix E Table 10. Aggregate rows only."""
from itertools import product
from math import exp, log, sqrt
from statistics import NormalDist


def denominators(events, pct, cap):
    # Allow ties in either direction.
    return [n for n in range(events, cap+1) if abs(events*100-n*pct)*2 <= n]


def wald(a,n,b,m,add=0):
    x,y,z,w = (k+add for k in (a,n-a,b,m-b))
    odds = x*w/(y*z)
    se = sqrt(1/x+1/y+1/z+1/w)
    return odds, odds*exp(-1.96*se), odds*exp(1.96*se), 2*NormalDist().cdf(-abs(log(odds)/se))


def audit(a,p,b,q,expected):
    n,m = 322,233
    printed = wald(a,n,b,m)
    print("header OR, lower, upper, nominal p",printed)
    assert tuple(round(x,2) for x in printed[:3])==expected
    intervention = denominators(a,p,n)
    usual = denominators(b,q,m)
    print("respondent n ranges", (min(intervention),max(intervention)),(min(usual),max(usual)))
    estimates = [wald(a,i,b,j) for i,j in product(intervention,usual)]
    assert all(lo<=1<=hi for _,lo,hi,_ in estimates)
    print("pairs",len(estimates),"OR, lower, upper, p ranges",[(min(x),max(x)) for x in zip(*estimates)])
    return intervention,usual


if __name__ == '__main__':
    ni,nc = audit(128,72,117,74,(.65,.47,.92))
    assert ni==[177,178,179] and nc==[158,159]
    audit(2,2,6,5,(.24,.05,1.18))
    # Common possible outcome prevalence among those without a measurement.
    for r in [0,.25,.5,.75,1]:
        rd = [100*((128+r*(322-i))/322-(117+r*(233-j))/233) for i,j in product(ni,nc)]
        print('unobserved rate',r,'RD pp',min(rd),max(rd))
    zero = wald(0,1353,0,990,.5)
    assert tuple(round(v,2) for v in zero[:3]) == (.73,.01,36.91)
    print('zero event half-cell correction',zero)
    # Sensitivity scenario only. Equal risk r among unobserved people
    # in both arms, with denominators allowed by the printed percentages.
    from fractions import Fraction
    for i,j in product(ni,nc):
        r = Fraction(117*322-128*233, (322-i)*233-(233-j)*322)
        assert 0 < r < 1
        assert (128+r*(322-i))/322 == (117+r*(233-j))/233
        print('equal-risk crossover', i, j, r, float(r))

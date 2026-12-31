"""Sensitivity of the Dutch app comparison to unmeasured joint context."""
from fractions import Fraction as F
from math import comb

from judgement import HIGH, LOW
from routing import Split


def covariance(row):
    return F(row.yes*row.rest-row.other*row.missed, row.size**2)


def sharp(row):
    """Positive low-prevalence case. Reject infeasible equality constructions."""
    s = F(row.severe, row.size)
    t = F(row.volume, row.size)
    c = covariance(row)
    r = s + c/s
    # Equality with two conditionally independent strata. Each tuple
    # is (weight, severe probability, probability routed high).
    mixture = ((1-s/r, F(0), t-s), (s/r, r, t-s+r))
    if r < 2*s or not all(0 <= x <= 1 for group in mixture for x in group):
        raise ValueError("outside low-prevalence construction")
    return r, mixture


def reversals(row, strict=True):
    """All unordered two-stratum decompositions with every cell positive.

    Orient by increasing route rate. Given three counts the two determinant
    conditions impose an exact integer interval on the remaining count.
    """
    A, B, C, D = row.values()
    for a in range(1, A):
        for c in range(1, C):
            for b in range(1, B):
                lo = max(1, D-((B-b)*(C-c)-int(strict))//(A-a))
                hi = min(D-1, (b*c-int(strict))//a)
                for d in range(lo, hi+1):
                    x = Split(a,b,c,d)
                    y = row.minus(x)
                    if x.volume*y.size >= y.volume*x.size:
                        continue
                    ds = F(y.severe,y.size)-F(x.severe,x.size)
                    dt = F(y.volume,y.size)-F(x.volume,x.size)
                    yield max(abs(ds),dt), x, y


def summary():
    a = HIGH
    n, k, m = a.size, a.severe, a.volume
    # Uniform choice of m destinations conditional on these margins.
    tail = F(sum(comb(k,i)*comb(n-k,m-i) for i in range(a.yes,min(k,m)+1)),comb(n,m))
    print("within higher advice", a.information(), "bits")
    print("conditional on advice", a.information()*n/(n+LOW.size), "bits")
    print("conditional random selection tail", float(tail))
    print("unrestricted strata", sharp(a))
    for strict in (False,True):
        choices = list(reversals(a, strict))
        print(strict,len(choices),min(choices,key=lambda v:v[0]))


if __name__ == "__main__":
    summary()

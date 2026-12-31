"""HAMLETT Tables 1 and 2 and Methods. Utility in thousandths at month 24 only."""
from fractions import Fraction as F

# randomized, missing utility, observed cost, missing both, observed mean utility
MT = 179,99,79,99,877
DR = 168,71,97,68,792


def cells(row):
    n,mu,cost,neither,_ = row
    cost_only = mu-neither
    both = cost-cost_only
    counts = both,n-mu-both,cost_only,neither
    assert min(counts) >= 0 and sum(counts) == n
    return counts


def mean(row, shift, zero=0):
    n,missing,_,_,observed = row
    assert 0 <= zero <= missing and 0 <= observed+shift <= 1000
    return F((n-missing)*observed + (missing-zero)*(observed+shift),n)


def difference(shift,zero):
    return mean(DR,shift,zero)-mean(MT,-shift)


if __name__ == '__main__':
    assert cells(MT)==(79,1,0,99) and cells(DR)==(94,3,3,68)
    print('both, utility only, cost only, neither',tuple(map(sum,zip(cells(MT),cells(DR)))))
    for zero in (0,4):
        first = next(s for s in range(209) if difference(s,zero)>0)
        assert difference(first-1,zero)<=0
        print('zeros, first positive shift, gaps at 0 and 120',
              zero,first,float(difference(0,zero)),float(difference(120,zero)))

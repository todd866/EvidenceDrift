"""Marginal reconstructions only. No individual records."""
from fractions import Fraction as F
import capacity

# MTC, non-MTC (including transfers), transfers. Table 1, PMC12170723.
AGE = ((3543,1951,293),(2354,1992,152),(424,635,13))
ISS = ((3397,3175,257),(2924,1403,201))
TOTAL = (6321,4578,458)


def direct(row, overlap):
    m,n,t = row
    if not 0 <= t <= n or m < t * overlap:
        raise ValueError("invalid transfer count")
    return F(m - t*overlap, m+n-t*overlap)


def subtract(a,b):
    return tuple(x-y for x,y in zip(a,b,strict=True))


def split(high_m):
    # Same age x severity counts and transfer counts in both witnesses.
    high = tuple((m,k-m,t) for m,k,t in zip(high_m,(2400,1600,327),(135,60,6),strict=True))
    low = tuple(map(subtract,AGE,high))
    return low,high


def prefix():
    # Only the two bracketing operating points are assumed.
    def counts(cut):
        row, = [r for r in capacity.rows() if r["region"]=="Utrecht" and r["cut"]==cut]
        return list(capacity.options(row,False))
    tight, loose = counts("0.0125"),counts("0.01")
    goal = (9*capacity.N["Utrecht"][0]+9)//10
    if not max(tight)[0] < goal <= min(loose)[0]:
        raise ValueError("cuts do not bracket target")
    return (goal+min(y for x,y in tight),goal+max(y for x,y in loose))


if __name__ == "__main__":
    for overlap in (False,True):
        print("overlap",overlap)
        for r in (TOTAL,*AGE,*ISS,subtract(TOTAL,AGE[-1])):
            print(r,float(round(100*direct(r,overlap),2)))
        for a in ((1770,1054,100),(1590,1054,280)):
            print("high",*[float(round(100*direct(r,overlap),2)) for r in split(a)[1]])
    print("Utrecht",prefix())

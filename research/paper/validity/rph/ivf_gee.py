"""Outer bounds for a candidate marginal log model, not a fit to the trial."""
import csv
from itertools import product
from math import log, erfc, sqrt
import sys

# At-risk counts by fresh cycle, assessed cycles, severe events, first severe.
A=((253,136,56,14,2),456,6,4)
B=((266,136,58,16),474,5,3)


def squares(depth):
    return sum((2*j+1)*k for j,k in enumerate(depth))


def variance(arm,event_squares,exposure_sum,cycle_squares):
    _,n,e,_=arm
    p=e/n
    return (event_squares-2*p*exposure_sum+p*p*cycle_squares)/e**2


def bounds(arm,distinct):
    depth,n,e,f=arm
    if not f<=distinct<=e or e-f!=2:
        raise ValueError('requires two post-first severe events')
    k=len(depth)
    s=squares(depth)
    # At most two repeats. Each extra event adds 2 to 3 cross terms
    # on average, with the maximum when both repeats share one woman.
    low=variance(arm,e+2*(e-distinct),k*e,s-(2*k-1)*(sum(depth)-n))
    high=variance(arm,e+3*(e-distinct),e,s)
    return low,high


def pvalue(x,y):
    delta=abs(log((6/456)/(5/474)))
    return erfc(delta/sqrt(2*(x+y)))


def grid():
    for a,b in product(range(4,7),range(3,6)):
        low,high=[pvalue(x,y) for x,y in zip(bounds(A,a),bounds(B,b))]
        yield [a,b,f'{low:.6f}',f'{high:.6f}',int(low<=.7125 and high>=.7115)]


def examples(arm):
    depth,n,e,f=arm
    # Unassessed cycles are second cycles of different two-cycle noncases.
    # Case depths 1..3 have spare capacity in both arms after these removals.
    k2=squares(depth)-3*(sum(depth)-n)
    for i,j in product(range(1,4),range(2,4)):
        yield i,j,variance(arm,e,i*f+j*(e-f),k2)


def compatible():
    for (i,j,x),(k,l,y) in product(examples(A),examples(B)):
        p=pvalue(x,y)
        if .7115<=p<.7125:
            return i,j,k,l,p
    raise ValueError('no count-compatible example')


if __name__=='__main__':
    w=csv.writer(sys.stdout,lineterminator='\n')
    w.writerow('distinct_reduced distinct_standard p_min_outer p_max_outer intersects'.split())
    w.writerows(grid())
    print(compatible(),file=sys.stderr)

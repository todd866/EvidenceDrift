"""Outer bounds for a nested fixed Mantel-Haenszel odds ratio."""
from fractions import Fraction as F
from itertools import product
from math import exp, sqrt

ALL=(120,109,133)
BOTH=(107,92,125)


def logs(x):
    # log x = 2 atanh((x-1)/(x+1)), x >= 1. Geometric tail.
    if x<1:
        raise ValueError('ratio')
    t=(x-1)/(x+1)
    lo=sum(2*t**i/i for i in range(1,16,2))
    return lo,lo+2*t**17/(17*(1-t*t))


def weights(row):
    r,l,h=map(lambda i:F(i,100),row)
    e=F(1,200)
    if not (r-e>1 and l>e and h-e>l+e):
        raise ValueError('requires OR above one and ordered positive limits')
    low=logs((h-e)/(l+e))[0]/F('3.92')
    high=logs((h+e)/(l-e))[1]/F('3.9198')
    return (r-e,r+e),(1/((r+e)*high**2),1/low**2)


def bound(total=ALL,part=BOTH,drift=0):
    (t,u),(b,c)=weights(total)
    (s,r),(d,f)=weights(part)
    if drift<0 or b<=f+drift:
        raise ValueError('cannot certify positive residual weight')
    corners=[(x*y-z*w+a)/(y-w+j)
             for x,y,z,w,a,j in product((t,u),(b,c),(s,r),(d,f),
                                         (-drift,drift),(-drift,drift))]
    return min(corners),max(corners),b-f-drift


def mh(rows):
    A=B=P=Q=0.
    for a,b,c,d in rows:
        n=a+b+c+d
        x,y=a*d/n,b*c/n
        A+=x
        B+=y
        P+=x*(a+d)/n
        Q+=y*(a+d)/n
    k=(P/A+Q/B)/2
    return A/B,k/A+(1-k)/B


if __name__=='__main__':
    for row in (ALL,BOTH):
        print(row,tuple(map(float,weights(row)[1])))
    for i in (0,1):
        l,h,b=map(float,bound(drift=i))
        print(i,l,h,b,'lower Wald envelope',l*exp(-1.96/sqrt(b)))

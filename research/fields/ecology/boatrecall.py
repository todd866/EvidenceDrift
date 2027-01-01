"""Fit expected report margins and reverse-tie counts. No household records."""
from fractions import Fraction as F
from itertools import product

N = 317*316
A,B,C = 2312,1982,1183
U,R = A+B-C,2088


def reports(x,y):
    # False alarms for giving and receiving. Solve for true count and sensitivities.
    t = (A-N*x)*(B-N*y)/(C-y*A-x*B+N*x*y)
    a,b = x+(A-N*x)/t,y+(B-N*y)/t
    if not (0<=x<a<=1 and 0<=y<b<=1 and 0<t<N/2):
        return None
    return t,a,b


def both(i,j,a,b,x,y,w):
    # i and j indicate real transfers in opposite directions.
    # Within each household, a common uniform threshold is used with probability w.
    def neither(p,q):
        return (1-w)*(1-p)*(1-q)+w*(1-max(p,q))
    p,q = (a,b) if i else (x,y)
    r,s = (a,b) if j else (x,y)
    return 1-(1-p)*(1-q)-(1-r)*(1-s)+neither(p,s)*neither(r,q)


def fit(x,y,w):
    base = reports(x,y)
    if base is None:
        return None
    t,a,b = base
    k,h,l = (both(i,j,a,b,x,y,w) for i,j in [(1,1),(1,0),(0,0)])
    m = (R-2*t*h-(N-2*t)*l)/(k-2*h+l)
    def loss(u,v):
        return t*(1-u)+(N-t)*v
    losses = (loss(a+b-a*b,x+y-x*y),loss(a,x),loss(b,y),loss(a*b,x*y))
    return t,a,b,m,losses


def trace(x,y,w):
    t,a,b,m,loss = fit(x,y,w)
    # Count both orientations. Same household lists partner twice vs both list giving.
    same = two_give = two_receive = 0
    for i,j,n in [(1,1,m),(1,0,t-m),(0,1,t-m),(0,0,N-2*t+m)]:
        p,q = (a,b) if i else (x,y)
        r,s = (a,b) if j else (x,y)
        same += n*((1-w)*p*s+w*min(p,s))
        two_give += n*p*r
        two_receive += n*q*s
    return same,two_give,two_receive


def main():
    for f,w in [(2,0),(4,0),(6,0),(6,5),(6,8),(6,10)]:
        t,a,b,m,loss = fit(F(f,1000),F(f,1000),F(w,10))
        print('per thousand',f,'coupling',w/10,'true, sensitivities, mutual fraction, losses',
              *(f'{float(v):.5f}' for v in (t,a,b,m/t,*loss)))
        if m<=t:
            print("same, both give, both receive",*(round(float(v),2) for v in trace(F(f,1000),F(f,1000),F(w,10))))
    for w in [0,.5,.8,1]:
        tally = [0]*4
        ratios = []
        for i,j in product(range(100),repeat=2):
            row = fit(i/10000,j/10000,w)
            if row:
                t,a,b,m,loss = row
                if min(a,b)>=.55 and 0<=m<=t:
                    ratios.append(m/t)
                    tally[loss.index(min(loss))]+=1
        print('coupling',w,'valid',len(ratios),'best rule',tally,'range',
              round(min(ratios),4),round(max(ratios),4))


if __name__=='__main__':
    main()

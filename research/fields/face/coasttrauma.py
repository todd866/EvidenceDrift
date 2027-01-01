"""Aggregate comparisons from the two studies cited in COASTTRAUMA.md."""
from fractions import Fraction as F
from math import comb, sqrt

MEN=(3,29,4)
WOMEN=(7,26,2)
CRANIA=62

def all_middle(m,w):
    return F(comb(MEN[1],m),comb(sum(MEN),m))*F(comb(WOMEN[1],w),comb(sum(WOMEN),w))

def wilson(x,n,z=1.959963984540054):
    p=x/n
    c=p+z*z/(2*n)
    d=z*sqrt(p*(1-p)/n+z*z/(4*n*n))
    return (c-d)/(1+z*z/n),(c+d)/(1+z*z/n)

def contrast(x,n,y,m):
    # Newcombe hybrid score interval, independent binomial groups.
    a,b=wilson(x,n)
    c,d=wilson(y,m)
    p,q=x/n,y/m
    delta=p-q
    return tuple(round(100*t,2) for t in (p,q,delta,
        delta-sqrt((p-a)**2+(d-q)**2),delta+sqrt((b-p)**2+(q-c)**2)))

def run():
    print('Tapera %, Cabecuda %, difference and descriptive 95% limits in points')
    for args in [(6,71,3,62),(5,71,3,62),(3,71,2,62),(3,71,3,62),(3,55,2,62)]:
        print(args,contrast(*args))
    print('all middle conditional on recorded totals by sex')
    for m,w in [(5,1),(4,1),(2,1),(3,0)]:
        print(m,w,all_middle(m,w),round(float(all_middle(m,w)),5))
    print('minimum male comparator denominator giving higher Tapera skull fraction')
    for k in (2,3):
        for x,n in [(2,29),(2,36)]:
            print(k,x,n,min(b for b in range(k,CRANIA+1) if x*b>k*n))
    print('one-sided 95% upper probability with zero observed')
    for n in (10,37,71):
        print(n,round(100*(1-.05**(1/n)),2))

if __name__=='__main__':
    run()

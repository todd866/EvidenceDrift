"""Recombine mutually exclusive response categories in Wheeler (2010), Results."""
from fractions import Fraction as F
from math import comb

# total, escape (also vigilant), vigilance only
NATURAL = (44,12,11)
FEEDING = (105,8,23)
PLACES = ((30,2,5),(17,4,6),(54,2,12))


def rates(row):
    n,e,v = row
    return F(e+v,n), F(e,e+v), F(e,n), F(v,n), F(v,n-e)


def split(a,b):
    x,y,*_ = rates(a)
    u,v,*_ = rates(b)
    return (x-u)*(y+v)/2, (y-v)*(x+u)/2


def exact(totals, successes):
    """Probability-ordered fixed-margin 2 by 3 tail under exchangeability."""
    a,b,c = totals
    n = sum(successes)
    def weight(i,j,k):
        return comb(a,i)*comb(b,j)*comb(c,k)
    obs = weight(*successes)
    tail = 0
    for i in range(min(n,a)+1):
        for j in range(min(n-i,b)+1):
            k = n-i-j
            if k<=c:
                w = weight(i,j,k)
                if w<=obs:
                    tail += w
    return F(tail,comb(a+b+c,n))


def fills():
    for on in range(5):
        for near in range(5-on):
            yield tuple((n+h,e,v) for (n,e,v),h in zip(PLACES,(on,near,4-on-near)))


def main():
    def pct(xs):
        return ' '.join(f'{float(100*x):.3f}' for x in xs)
    print('group any escape_given_any escape only only_given_no_escape (%)')
    for label,row in zip(('natural','feeding','on','adjacent','far'),(NATURAL,FEEDING,*PLACES)):
        print(label,pct(rates(row)))
    print('escape gap (points) due to any and conditional shares',pct(split(NATURAL,FEEDING)))
    n,e,v = zip(*PLACES)
    for label,totals,hits in [('escape',n,e),('only',n,v),
                              ('any',n,[x+y for x,y in zip(e,v)]),
                              ('escape_given_any',[x+y for x,y in zip(e,v)],e)]:
        print(label,'reference tail',f'{float(exact(totals,hits)):.6f}')
    for i in (0,2):
        gaps = [rates(p[1])[0]-rates(p[i])[0] for p in fills()]
        print('adjacent minus',('on','adjacent','far')[i], 'bounds (points)',pct((min(gaps),max(gaps))))
    tails = [exact([n for n,e,v in p],[e+v for n,e,v in p]) for p in fills()]
    print('any-response tail range', f'{float(min(tails)):.6f}', f'{float(max(tails)):.6f}')


if __name__ == '__main__':
    main()

"""Bird & Bliege Bird (1997) Table 1, three estimates of edible mass in grams."""
from fractions import Fraction as F
from itertools import product

# Lambis, Asaphis, Cypraea, Trochus, Hippopus, Nerita, Strombus, Vasum, Tridacna
HOME = (3660,3500,3460,1570,1480,1050,230,150,0)
FOLLOW = (8140,2210,380,570,13560,720,50,12,6150)
ALL = (32370,4340,2230,4140,58550,2070,1830,80,37140)
SHELL = (39780,10360,10550,7550,12870,3490,1550,1010,0)
RATIO = (92,338,278,208,115,301,148,148,170)  # per thousand
REBUILT = tuple(F(x*y,1000) for x,y in zip(SHELL,RATIO))
CLAMS = (4,8)


def share(row):
    return F(sum(row[i] for i in CLAMS),sum(row))


def breadth(row):
    return F(sum(row)**2,sum(x*x for x in row))


def distance(a,b):
    return sum(abs(F(x,sum(a))-F(y,sum(b))) for x,y in zip(a,b))/2


def extremes(row,pct):
    # Smallest breadth is attained at a box corner. Largest at a common
    # clipping level, found by enumerating the possible active bounds.
    if not 0 <= pct < 100 or not any(row) or min(row)<0:
        raise ValueError('Need a positive total and a relative band below 100%')
    limits = sorted((x*(100-pct),x*(100+pct)) for x in row)
    if max(l for l,u in limits if u) <= min(u for l,u in limits if u):
        candidates = [F(sum(u>0 for l,u in limits))]
    else:
        candidates = []
    low = min(map(breadth,product(*limits)))
    for i in range(len(row)+1):
        for j in range(i,len(row)+1):
            fixed = [u for l,u in limits[:i]]+[l for l,u in limits[j:]]
            if not sum(fixed):
                continue
            t = F(sum(x*x for x in fixed),sum(fixed))
            z = [max(l,min(t,u)) for l,u in limits]
            if sum(x*x for x in z) == t*sum(z):
                candidates.append(breadth(z))
    return low,max(candidates)


def main():
    for label,row in [('home',HOME),('rebuilt',REBUILT),('household',FOLLOW),('all',ALL)]:
        print(label,sum(row),sum(x>0 for x in row),f'{float(share(row))*100:.3f}%',
              f'{float(breadth(row)):.4f}',f'{float(distance(HOME,row)):.4f}')
    print('household to all distance',float(distance(FOLLOW,ALL)))
    print('without both clam genera')
    for row in (HOME,FOLLOW,ALL):
        print(round(float(breadth([x for i,x in enumerate(row) if i not in CLAMS])),4))
    for p in (10,15,20,25,30,35):
        a,b = extremes(HOME,p),extremes(FOLLOW,p)
        print(p,*(f'{float(x):.5f}' for x in (*a,*b)),a[0]>b[1])


if __name__ == '__main__':
    main()

"""Cross-twin predictions from hypothetical joint models, using reported margins."""
from math import sqrt
from pathlib import Path
import sys
import xml.etree.ElementTree as ET


def rows(path, number):
    table = ET.parse(path).findall('.//table-wrap')[number-1]
    return [[' '.join(''.join(c.itertext()).split()) for c in r]
            for r in table.findall('.//tr')]


def read(root):
    estimates = []
    for i in [3,4]:
        table = rows(root/'grip.xml',i)
        for j in [5,10]:
            label,b0,ci0,b,ci = table[j]
            assert label == 'Aggression-Antisociality'
            estimates.append((float(b0.rstrip('*')),ci0,float(b.rstrip('*')),ci))
    slope = rows(root/'twin.xml',4)[3]
    assert slope[0]=='Slope'
    return estimates,float(slope[1].split()[0])


def bounds(r,t,s):
    # Positive semidefinite covariance of pair sums AND pair differences.
    a,b = sqrt((1+t)*(1+s)),sqrt((1-t)*(1-s))
    return max(-a-r,r-b),min(a-r,r+b)


def contrast(r,t,s,c):
    return (r-c)/sqrt((1-t)*(1-s))


def main(root):
    data,s = read(root)
    assert s == .80
    for name,(b0,ci0,r,ci) in zip(['Original boys','Newer boys','Original girls','Newer girls'],data):
        print(name,b0,ci0,'gain',r,ci,'variance %',round(100*r*r,2))
    print('Sensitivity: own r, rating resemblance, gain resemblance, cross range, difference r if cross=0')
    for _,_,r,_ in data[:2]:
        for t in [.3,.5,.7]:
            for u in [.65,s,.94]:
                lo,hi = bounds(r,t,u)
                d = contrast(r,t,u,0)
                print(f'{r} {t} {u} [{lo:.4f}, {hi:.4f}]',f'{d:.4f}' if abs(d)<=1 else 'infeasible')
        print('At gain resemblance .80, zero cross requires rating resemblance <=',
              round(1-r*r/(1-s),4))




def simulate(r,t,s,c):
    """Balanced two-level factorial simulation. Family and individual factors."""
    from itertools import product
    from statistics import correlation
    if not (c*c <= t*s and (r-c)**2 <= (1-t)*(1-s)):
        raise ValueError('Independent common and individual components insufficient')
    def pair(a,b,k,x,y):
        return sqrt(a)*x,k/sqrt(a)*x+sqrt(max(0,b-k*k/a))*y
    cases = []
    for f,g,x,y,z,w in product([-1,1],repeat=6):
        u,v = pair(t,s,c,f,g)
        a,b = pair(1-t,1-s,r-c,x,y)
        d,e = pair(1-t,1-s,r-c,z,w)
        cases.append((u+a,v+b,u+d,v+e,a-d,b-e))
    A,B,C,D,X,Y = zip(*cases)
    return [correlation(i,j) for i,j in [(A,B),(A,C),(B,D),(A,D),(X,Y)]]


if __name__ == '__main__':
    main(Path(sys.argv[1]))
    print('Synthetic: own, rating resemblance, gain resemblance, cross, differences')
    for c in [0,.14,.28]:
        print(' '.join(f'{v:.4f}' for v in simulate(.28,.50,.80,c)))

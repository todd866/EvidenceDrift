"""Finite-population detection effects conditional on already classified cells."""
from collections import defaultdict
from fractions import Fraction as F
from math import comb
from cap_screen import run,assess


def profiles(folder):
    groups=defaultdict(lambda:defaultdict(list))
    for key,r in run(folder):
        groups[key][r[0],r[2]].append(assess(key,r)=='review')
    return {k:list(v.values()) for k,v in groups.items()}


def hit(n,k,budget):
    if not 0<=k<=n or budget<0:
        raise ValueError('bad counts')
    b=min(n,budget)
    return 1-F(comb(n-k,b),comb(n,b))


def distribution(probs):
    result=[F(1)]
    for p in probs:
        if not 0<=p<=1:
            raise ValueError('invalid probability')
        result=[v*(1-p)+u*p for u,v in zip([0]+result,result+[0])]
    return result


def exposure(groups,budget,columns=False):
    probs=[]
    for cells in groups.values():
        flags=[any(col) for col in cells] if columns else [x for col in cells for x in col]
        probs.append(hit(len(flags),sum(flags),budget))
    law=distribution(probs)
    return sum(probs),law[0],next(k for k in range(len(law)) if sum(law[:k+1])>=F(95,100))


def display(folder):
    groups=profiles(folder)
    print('papers, columns, entries',len(groups),sum(map(len,groups.values())),
          sum(len(col) for v in groups.values() for col in v))
    for columns,limits in [(False,[4,10,20,40,80,160]),(True,[1,2,3,5,10])]:
        for b in limits:
            mean,zero,q95=exposure(groups,b,columns)
            print('columns' if columns else 'entries',b,round(float(mean),5),round(float(zero),5),q95)


if __name__=='__main__':
    import sys
    from pathlib import Path
    display(Path(sys.argv[1]))

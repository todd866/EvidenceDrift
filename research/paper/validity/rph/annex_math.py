"""Rounding-aware check of printed anticipated absolute risks, per thousand."""
from fractions import Fraction as F
import csv
import re
import sys
from pathlib import Path

EFFECT=re.compile(r'\b(OR|RR)\s+(\d+\.\d+)\b')


def bounds(s):
    v=F(s)
    unit=F(1,2*10**len(s.partition('.')[2]))
    return max(F(0),v-unit),v+unit


def inverse(kind,y,r):
    if not 0<=y<=1000 or r<=0 or kind not in ('OR','RR'):
        raise ValueError('invalid risk or ratio')
    return y/r if kind=='RR' else 1000*y/(r*(1000-y)+y)


def feasible(kind,base,risks,ratios):
    if not 0<=base<=1000 or len(ratios)!=3 or len(risks)!=3:
        raise ValueError('invalid dimensions')
    if not 0<=risks[0]<=risks[1]<=risks[2]<=1000 or not 0<F(ratios[0])<=F(ratios[1])<=F(ratios[2]):
        raise ValueError('invalid order')
    lo=max(0,base-F(1,2))
    hi=min(1000,base+F(1,2))
    for y,r in zip(risks,ratios):
        a,b=bounds(r)
        lo=max(lo,inverse(kind,max(0,y-F(1,2)),b))
        hi=min(hi,inverse(kind,min(1000,y+F(1,2)),a))
    return lo,hi


def extract(text):
    for p,page in enumerate(text.split('\f')[:44],1):
        ordinal=0
        for block in re.split(r'\n *\n',page):
            if not EFFECT.search(block):
                continue
            ordinal+=1
            (kind,point),=EFFECT.findall(block)
            cells=sorted((m.start(),int(m[1])) for l in block.splitlines()
                         for m in re.finditer(r'\b(\d+) per\b',l))
            (x,base),(z,target)=cells
            (lower,upper),=re.findall(r'\((\d+) to (\d+)\)',block)
            mid,a,b=re.findall(r'\b\d+\.\d+\b',block)
            if mid!=point or z<=x or block.count('1,000')!=2:
                raise ValueError((p,ordinal,'layout'))
            risks=(int(lower),target,int(upper))
            ratios=(a,mid,b)
            lo,hi=feasible(kind,base,risks,ratios)
            exact=all(abs(inverse(kind,y,F(r))-base)==0 for y,r in zip(risks,ratios))
            yield [p,ordinal,kind,base,*risks,*ratios,
                   'incompatible' if lo>hi else 'exact' if exact else 'compatible']


if __name__=='__main__':
    rows=list(extract(Path(sys.argv[1]).read_text()))
    out=csv.writer(sys.stdout,lineterminator='\n')
    out.writerow('page ordinal kind baseline low target high ratio_low ratio ratio_high arithmetic'.split())
    out.writerows(rows)

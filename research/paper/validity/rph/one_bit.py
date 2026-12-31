"""One threshold answer versus a full cell count for several clinical questions."""
from fractions import Fraction as F
from itertools import product
from operator import itemgetter
from pathlib import Path
import sys

import falls
from disclosure import best_bits, project, rank, span, sign_bits
from older import AGE, CALL, DEAD, DEAD_CALLED
from rescan import read

AGE_QUERIES={k:itemgetter(i) for i,k in enumerate(('65–74','75–84','85+'))}


def age_panel(exposed,total,weights):
    other=tuple(n-a for n,a in zip(AGE,exposed,strict=True))
    constants=[F(100*w,sum(weights)) for w in weights]
    slope=[w*(F(1,a)+F(1,b)) for w,a,b in zip(constants,exposed,other,strict=True)]
    base=sum(w*d/b for w,d,b in zip(constants,DEAD,other))
    def values():
        for x,y in product(range(DEAD[0]+1),range(DEAD[1]+1)):
            v=x,y,total-x-y
            if all(0<=j<=a and 0<=d-j<=b for j,d,a,b in zip(v,DEAD,exposed,other)):
                yield v
    return project(values(),lambda v:sum(s*j for s,j in zip(slope,v))-base,AGE_QUERIES)


def imaging(a,b,selected):
    return project(product(range(a.cap(selected)+1),range(b.cap(selected)+1)),
                   lambda v:100*(b.rate(v[1])-a.rate(v[0])),
                   {'before':itemgetter(0),'after':itemgetter(1)})


def describe(label,groups):
    initial=span(next(iter(groups.values())).values())
    if not initial.sign: print("sign resolving",sign_bits(groups))
    print(label,'base',float(initial.width),'counts',[(k,round(float(w),4)) for k,w in rank(groups)])
    for key,parts in best_bits(groups):
        print('bit',key,[(round(float(i.low),4),round(float(i.high),4)) for i in parts.values()])


if __name__=='__main__':
    root=Path(sys.argv[1])
    falls.read(root)
    for label,exposed,total in [('calls',CALL,DEAD_CALLED),('falls',falls.FALL,207)]:
        for pop,w in [('all',AGE),('exposed',exposed),('other',tuple(n-a for n,a in zip(AGE,exposed)))]:
            describe(label+' '+pop,age_panel(exposed,total,w))
    for selected in (False,True):
        describe('scans '+str(selected),imaging(*read(root),selected))

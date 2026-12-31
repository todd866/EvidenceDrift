"""Wunderink follow-up Table 2. Finite-cohort bounds, no imputation model."""
from fractions import Fraction as F
from itertools import product

# Initial study cohort, located and consented, symptoms, function, both.
DR = (65,52,36,24,21)
MT = (63,51,34,10,9)


def split(row):
    n,k,s,f,b = row
    cells = b,s-b,f-b,k-s-f+b
    assert min(cells) >= 0 and sum(cells) == k <= n
    return cells


def gap(a,b,index,death=None):
    """Positive gap favours DR. Optional single known death counts as no recovery."""
    assert death in (None,'DR','MT')
    limits = [r[0]-r[1]-int(death == name) for r,name in ((a,'DR'),(b,'MT'))]
    cases = [(F(a[index]+x,a[0])-F(b[index]+y,b[0]),x,y)
             for x,y in product(*(range(m+1) for m in limits))]
    return min(cases),max(cases),[(x,y) for d,x,y in cases if d<=0]


if __name__ == '__main__':
    assert split(DR) == (21,15,3,13) and split(MT) == (9,25,1,16)
    for i in (2,3,4):
        observed = F(DR[i],DR[1])-F(MT[i],MT[1])
        low,high,reverse = gap(DR,MT,i)
        print(i,'observed, lower, upper in pp',*(round(100*x,3) for x in (observed,low[0],high[0])))
    assert reverse == [(0,12)]
    assert gap(DR,MT,3)[0][0] > 0
    assert gap(DR,MT,4,'DR')[2] == [(0,12)]
    assert not gap(DR,MT,4,'MT')[2]

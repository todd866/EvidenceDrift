"""Keep the comparator, endpoint and observation rule explicit."""
from fractions import Fraction as F
from dataclasses import dataclass


@dataclass(frozen=True)
class Arm:
    assigned:int
    retained:int
    tested:int
    suppressed:int

    def __post_init__(self):
        if not (0<=self.suppressed<=self.tested<=self.assigned and
                0<=self.retained<=self.assigned and self.tested):
            raise ValueError('invalid arm')

    def rates(self):
        return (F(self.retained,self.assigned),F(self.tested,self.assigned),
                F(self.suppressed,self.assigned),F(self.suppressed,self.tested))


# Three-month facility, three-month community, six-month community.
TRIALS={
    'Zimbabwe':(Arm(1919,1784,865,857),Arm(1335,1265,566,564),Arm(1546,1477,113,105)),
    'Lesotho':(Arm(1898,1842,1503,1482),Arm(1558,1504,1126,1104),Arm(1880,1781,1285,1263))
}


def difference(a,b):
    return tuple(x-y for x,y in zip(a.rates(),b.rates(),strict=True))


def margin(a,b):
    # Observed success counts, observed totals, assigned totals.
    def rates(row):
        y,o,n=row
        if not (0<=y<=o<=n and o):
            raise ValueError('invalid totals')
        return F(y,o),F(y,n),F(y+n-o,n)
    x,l,h=rates(a)
    y,m,k=rates(b)
    return x-y,l-m,l-k,h-m


def pp(seq):
    return [round(float(100*v),4) for v in seq]


if __name__=='__main__':
    for name,(f,c,s) in TRIALS.items():
        for label,a,b in [('six-facility',s,f),('six-community',s,c),('three-community-facility',c,f)]:
            print(name,label,pp(difference(a,b)))
    print('INTERVAL observed, all missing fail, minimum, maximum',
          pp(margin((2729,2981,3099),(2356,2726,2896))))

"""Paired EPDS margins. Descriptive reconstruction only, no cluster inference."""
from fractions import Fraction as F
for c,n,t,m,expected in [(83,767,113,1474,(1082,767)),(67,147,93,271,(4558,3432))]:
    u,v=F(c,n),F(t,m)
    assert (round(10000*u),round(10000*v))==expected
    print('usual, trained, difference pp, net equivalents, gross upper equivalents',
          *map(float,(u,v,100*(u-v),m*(u-v),m*min(u,1-v))))
    for both in [v, F(1,4) if t==93 else 0]:
        cells=(both,u-both,v-both,1-u-v+both)
        assert min(cells)>=0 and sum(cells)==1
        print('synthetic gross, reverse',float(m*cells[1]),float(m*cells[2]))
assert (83+67,767+147,113+93,1474+271)==(150,914,206,1745)
print('12 month difference pp',100*(48/499-65/951))

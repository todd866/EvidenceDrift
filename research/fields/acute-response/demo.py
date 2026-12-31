"""Reproduce CD006237.pub4 analyses 16.1 and 16.3 with the printed inputs."""
from contextlib import redirect_stdout
from io import StringIO
from math import sqrt
with redirect_stdout(StringIO()):
    from absence import pool, g

# Krogh 2009 table 3 and Cochrane 16.1.1. Follow-up N is a sensitivity
# assumption for this outcome. No participant is added to the published pool.
def strength(m):
    row=(1.4,4.4,46,14.5,20.7,m)
    pooled_sd=sqrt((45*4.4**2+(m-1)*20.7**2)/(45+m-1))
    effect,var=g(*row)
    result=(effect,effect-1.96*sqrt(var),effect+1.96*sqrt(var))
    print("strength",m,"pooled SD",pooled_sd,result)
    return result[0]
split=strength(19)
full=strength(37)
print("increase %",100*(split/full-1))
assert round(split,2)==-1.11
# Equal weighting of group variances, unaffected by sample size allocation.
print("unadjusted d with equal variance weights",-13.1/sqrt((4.4**2+20.7**2)/2))
# Both aerobic inputs copied as printed. Trial 2 also has a natural
# reconstruction from % attending over 10 days, converted to absent days.
rows=[(11.2,19.2,46,14.5,20.7,19),(25.22,2.85,56,25.24,2.6,59)]
attend=(84.8,28.5,56,84.6,26,59)
a,s,n,b,t,m=attend
missing=((100-a)/10,s/10,n,(100-b)/10,t/10,m)
sym=[(11.9,6.5,46,10,5.6,19),(11.3,6.6,56,10.5,6.4,59)]
def check(inputs,expected):
    values=pool(inputs)[0]
    print(values)
    assert tuple(round(v,2) for v in values)==expected
    return values
absence=check(rows,(-.06,-.36,.24))
natural=check([rows[0],missing],(-.06,-.36,.24))
assert all(abs(x-y)<1e-12 for x,y in zip(absence,natural))
check(sym,(.18,-.12,.48))

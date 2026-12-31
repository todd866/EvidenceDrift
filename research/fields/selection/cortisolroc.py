"""Exact integer checks for Jiang Table 4 and adjacent rank summaries."""
from itertools import product
from math import sqrt

def hits(rate, cap):
    return {n:k for n in range(1,cap+1) for k in range(n+1)
            if 2*abs(1000*k-rate*n) <= n}

cases = hits(893,33)
assert cases == {28:25}
assert hits(526,99).keys() & hits(544,99).keys() == {57}
for specificity,auc,rho in [(526,728,314),(544,713,312)]:
    # Worst endpoint for three-decimal rounding, all in units of 1/2000.
    delta = 2*auc-1001
    upper = 2*rho+1
    controls = hits(specificity,99)
    print('cases',cases,'controls',controls)
    for m,n in [(32,99),(33,98),*product(cases,controls)]:
        num = 12*m*n*delta**2
        den = (m+n)**2-1
        assert num > upper**2*den
        print(m,n,'minimum |rho|',sqrt(num/den)/2000,'upper printed',upper/2000)

# Independent check on the identity with midranks, exhaust all ordered
# score sequences on three levels in a toy 3-case/4-control sample.
checked = 0
for scores in product(range(3),repeat=7):
    m,n = 3,4
    if len(set(scores)) == 1:
        continue
    centered = [sum((x>y)-(x<y) for y in scores) for x in scores]
    flags = [n]*m+[-m]*n
    dot = sum(x*y for x,y in zip(centered,flags))
    ss = sum(x*x for x in centered)*sum(y*y for y in flags)
    net = sum((x>y)-(x<y) for x in scores[:m] for y in scores[m:])
    assert dot == (m+n)*net
    assert dot**2*m*n*((m+n)**2-1) >= 3*net**2*ss
    checked += 1
assert checked == 2184
print('toy vectors',checked)

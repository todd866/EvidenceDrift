"""Cook et al, Schizophrenia Bulletin 2012, Table 3, printed pp 887–888."""
from math import erfc, sqrt, log, exp
from itertools import product

# intercept, assignment, time, assignment x time. Triples beta, SE column, p.
rows = {
    'global':[(.85,.07,0),(.06,.07,.360),(-.12,.02,0),(-.05,.02,.023)],
    'positive':[(22.29,15.09,0),(1.98,1.33,.182),(-3.01,-8.18,0),(-1.16,-2.21,.027)],
    'hope':[(21.79,46.68,0),(-.57,-1.21,.227),(.15,1.25,.213),(.40,2.37,.018)],
    'agency':[(10.69,.28,0),(-.26,.28,.355),(.12,.07,.089),(.24,.20,.020)],
    'pathway':[(11.07,.24,0),(-.27,.25,.276),(.03,.07,.607),(.14,.10,.140)],
    'environment':[(13.29,.30,0),(-.46,.31,.134),(.09,.08,.219),(.39,.11,.001)]}

def compatible(b, col, p, as_z):
    # Two-sided standard normal Wald screen, widened at all printed boundaries.
    if not as_z and col <= 0:
        return False
    vals = [erfc(abs(y if as_z else x/y)/sqrt(2))
            for x,y in product((b-.005,b+.005),(col-.005,col+.005))]
    return min(vals) <= p+.0005 and max(vals) >= p-.0005

for label, block in rows.items():
    se = [compatible(*r,False) for r in block]
    z = [compatible(*r,True) for r in block]
    print(label, 'as SE',se,'as z',z)
    if label in ('hope','positive'):
        assert all(z)
b,col,p = rows['hope'][-1]
print('hope ordinary log-link diagnostic', exp(b),exp(b-1.96*b/col),exp(b+1.96*b/col))
print('printed interval log-scale SE', (log(1.51)-log(1.47))/3.92)
print('agency possible p range',*[erfc(x/sqrt(2)) for x in (.245/.195,.235/.205)])

counts = [sum(compatible(*r, mode) for block in rows.values() for r in block)
          for mode in (False, True)]
assert counts == [15, 8]
assert [(key,i) for key,block in rows.items() for i,r in enumerate(block)
        if not any(compatible(*r,mode) for mode in (False,True))] == [('agency',3)]
assert sum([58,47,188,125,76]) == 494
assert 276-25 == 251 and 279-11 == 268 and 251+268 == 519

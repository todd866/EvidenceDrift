"""Gowda et al. 2018 Table 3. Means and absolute t in hundredths."""
from scipy.stats import t, norm
from math import sqrt
rows = [('physical',40,477,227,250),('chemical',116,419,214,204),
        ('ECT',29,306,148,158),('isolation',36,441,202,238),
        ('medication',63,447,215,232),('any',138,403,204,197)]
for name,n,a,b,s in rows:
    # Both means and printed statistic moved to favourable rounding limits.
    delta=(a-b-1)/100
    upper=(s+.5)/100
    lower=delta*sqrt((n-1)/(25-delta**2))
    assert lower>upper
    assert 2*norm.sf(upper)>.001
    possible=[k for k in range(1,n+1)
              if all(any((2*v-1)*k<=200*j<(2*v+1)*k for j in range(5*k+1))
                     for v in (a,b)) and delta**2*(k-1)<=upper**2*(25-delta**2)]
    print(name,n,round(lower,4),round(2*t.sf(s/100,n-1),6),'smaller n passing necessary checks',possible)
print('min complete-case decline given physical split',
      (40*4.795+160*3.255-18*5)/182-2.275)

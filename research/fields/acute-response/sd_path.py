"""Metapsy depression-psyctr 92cb46f (ODC-By), compared with four post-test rows."""
from hashlib import sha256
from math import sqrt
from pathlib import Path
from sys import argv
import pandas as pd
from scipy.stats import f

p = Path(argv[1])
assert sha256(p.read_bytes()).hexdigest() == '4695dcf3fb9e8852411ac53aedf592d697743b9bc081569abbe59eefd587d98d'
d = pd.read_csv(p, sep=';', decimal=',')
d = d[d.outcome_type.eq('msd')].copy()
assert len(d)==810
n = d.n_arm1+d.n_arm2
pool = (((d.n_arm1-1)*d.sd_arm1**2+(d.n_arm2-1)*d.sd_arm2**2)/(n-2))**.5
d['calc'] = (d.mean_arm2-d.mean_arm1)/pool*(1-3/(4*n-9))
delta = (d['.g']-d.calc).abs()
assert delta.notna().all()
print('endpoint rows, exact within 1e-9, absolute difference over 0.1',
      len(d),sum(delta<1e-9),sum(delta>.1))
print(d.loc[delta>.1,['study','instrument','.g','calc']])
d['linked'] = d.full_ref.str.contains(r'\bEseadi\b',na=False)
d['table'] = d['.g']
# Printed study means and counts are checked against the extraction below.
for study, instrument, m, s, k, v, t, l in [
    ('Eseadi, 2018','bdi-2',18.50,2.52,15,54.40,4.51,15),
    ('Eseadi, 2022','bdi-2',12.91,5.70,34,44.39,5.56,33),
    ('Victor-Aigbodion, 2023','bdi-2',14.91,7.02,45,43.47,7.31,45),
    ('Victor-Aigbodion, 2023','zung',44.13,5.35,45,62.21,5.51,44)]:
    ix, = d.index[d.study.eq(study)&d.instrument.eq(instrument)]
    row = d.loc[ix]
    assert (m,k,v,l)==(row.mean_arm1,row.n_arm1,row.mean_arm2,row.n_arm2)
    def g(a,b):
        return (v-m)*(1-3/(4*(k+l)-9))/sqrt(((k-1)*a*a+(l-1)*b*b)/(k+l-2))
    converted = g(s*sqrt(k),t*sqrt(l))
    print(study,instrument,'g, scaled, SD as printed',row['.g'],converted,g(s,t))
    assert abs(converted-row['.g'])<1e-12
    d.loc[ix,'table']=g(s,t)
print('equal study means',d.groupby('study')[['.g','table']].mean().mean())
b=d[d.instrument.eq('bdi-2')]
for c,a in b.groupby('condition_arm2'):
    rest=a[~a.linked].groupby('study')['.g'].mean()
    print(c,len(rest),rest.median(),rest.max(),a[a.linked]['.g'].tolist(),
          a[a.linked].table.tolist())
for value in [11.916,3.995]:
    print('F, p, partial eta squared',value,f.sf(value,1,28),value/(value+28))
for k,mean in [(15,18.50),(15,55.83),(44,62.21)]:
    assert not any(abs(100*total-k*round(100*mean))*2<=k for total in range(81*k))
# Conventional unadjusted two-arm interaction is the squared change-score t.
# Round four means and four SDs outwards by 0.005 each.
lower = 15*(36.40-.02)**2/((1.37+2.52+.01)**2+(2.64+4.51+.01)**2)
print('minimum interaction F under printed table assumptions',lower)
assert lower>298

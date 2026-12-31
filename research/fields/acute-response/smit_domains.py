"""Audit what is selected for the broad functional endpoint, not secondary pools."""
from contextlib import redirect_stdout
from io import StringIO
from math import hypot, sqrt
from collections import Counter

with redirect_stdout(StringIO()):
    from smit import ids, rows, fit, value

def show(label, keys):
    t = {3:4.302653, 5:2.776445, 9:2.306004}.get(len(keys))
    print(label, len(keys), tuple(round(x,4) for x in fit(keys,critical=t)[:3]))

for group in [None, 'SMI']:
    keys = ids('F',group)
    by = {i:rows[i]['outcome_subcategory'] for i in keys}
    print(group, Counter(by.values()))
    narrow = [i for i in keys if by[i] in {'Functioning','Social functioning'}]
    assert narrow == [15,17,42]
    for label, subset in [('all',keys),('QoL',[i for i in keys if by[i]=='QoL']),
                          ('other',[i for i in keys if by[i]!='QoL']),
                          ('function labels',narrow),('omit Salzer',[i for i in keys if i!=59])]:
        show(label,subset)

# Salzer Table 2, TU days at 12 months. Units below are thousandths.
assert 92320-70380 == 21940
assert 6805**2+7085**2 < 9830**2 < 6815**2+7095**2
assert 6815**2+7095**2 < 2*9825**2
print('TU independent SE combination',hypot(6.81,7.09))
for i in (59,60):
    r=rows[i]
    a,s,n,b,t,m=[value(r,x) for x in ('mean_arm1','sd_arm1','n_arm1','mean_arm2','sd_arm2','n_arm2')]
    df=n+m-2
    g=(a-b)/sqrt(((n-1)*n*s*s+(m-1)*m*t*t)/df)*(1-3/(4*df-1))
    print(i,'g as released',value(r,'.g'),'naive SE scenario',g)

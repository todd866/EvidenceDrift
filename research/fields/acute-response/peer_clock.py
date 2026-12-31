"""Verify published row fingerprints against a pinned aggregate release."""
import csv
from hashlib import sha256
from io import StringIO
from math import sqrt
from pathlib import Path
import sys
from urllib.request import urlopen

url = ('https://raw.githubusercontent.com/metapsy-project/data-peer-support-interventions/'
       '46236f9ea35edf5415d0f5c8fb4bde014a1ab921/data.csv')
raw = Path(sys.argv[1]).read_bytes() if len(sys.argv)>1 else urlopen(url,timeout=20).read()
assert sha256(raw).hexdigest() == 'a3e2ad7c3c31df26b3aa89575d50d86e9d6bc39273145fc2fcdc9db5cc8e74bb'
rows = {int(r['']):r for r in csv.DictReader(StringIO(raw.decode()),delimiter=';')}
def value(r,k):
    return float(r[k].replace(',','.'))
assert len(rows)==66 and len({r['study'] for r in rows.values()})==28
assert all(value(r,'time_weeks')<=12 for r in rows.values())

# Visit in months, then location in each arm. Row 30 uses medians.
checks = {4:(8,60.9,59.2),5:(8,67.5,64.8),29:(4,39,41),30:(4,22,22),
          31:(4,57,55),59:(6,4.65,4.53),60:(6,80.23,78.79),
          65:(3,4.49,4.36),66:(3,3.55,3.38)}
for key,expected in checks.items():
    assert tuple(value(rows[key],k) for k in ('time_weeks','mean_arm1','mean_arm2')) == expected
print('matched',len(checks),'distinct study labels',len({rows[i]['study'] for i in checks}))
print('strictly beyond 12 weeks even at 28 days/month',sum(m*28>84 for m,_,_ in checks.values()))
for i in (29,30,31):
    n,m = (int(rows[i][key]) for key in ('n_arm1','n_arm2'))
    assert (n,m)==((173,171) if i==30 else (218,216))
    print(i,n+m,'excess over interview n',n+m-344)
    if i!=30:
        # Same independent means and SDs, different denominators only.
        a,s,b,t = (value(rows[i],key) for key in ('mean_arm1','sd_arm1','mean_arm2','sd_arm2'))
        for x,y in ((n,m),(173,171)):
            radius=1.96*sqrt(s*s/x+t*t/y)
            print(x+y,round(a-b-radius,3),round(a-b+radius,3))

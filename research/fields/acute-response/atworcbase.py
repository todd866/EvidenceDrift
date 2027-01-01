"""AtWoRC economic model, 10.1017/S1092852919000853. Python standard library and curl."""
from decimal import Decimal as D
from hashlib import sha256
from pathlib import Path
import sys
from subprocess import check_output

prefix = 'https://static.cambridge.org/binary/version/id/urn:cambridge.org:id:binary:20200608141035943-0863:S1092852919000853:S1092852919000853_'
for key, digest in {
    'tab3':'6208f30db2464e3b2a5407603cb527bb09cdd77502f1a18b72ed6780d6b402c6',
    'tab4':'611ffedbb2735e0f5e719210e51261ff20b30420d34e025a67a07caca25abd53',
    'fig1':'269c7d1e456c1d8f2a27a88c3d1e0dc4355865de1a02e99339acab844ec083b0'
}.items():
    data = ((Path(sys.argv[1])/('at'+key+'.png')).read_bytes() if sys.argv[1:]
            else check_output(['curl','-fsSL','--max-time','40',prefix+key+'.png']))
    assert sha256(data).hexdigest()==digest

# Hand transcription from Table 4. Hours and currency to two places.
wage = D('26.68')
rows = [tuple(map(D,s.split())) for s in
        ['19.14 23.29 4.15 110.64','19.79 24.40 5.26 140.32','18.58 22.20 3.06 81.74']]
pool = rows[0][0]
for i,(base,end,gain,money) in enumerate(rows):
    own = end-base
    assert (abs(own-gain)<=D('.015')) == (i==0)
    assert end-pool==gain
    assert abs(money/wage-gain)<=D('.005')
    print('row',i,'implied baseline',end-gain,'own gain',own,'value',own*wage)
first, switch = rows[1:]
gap = first[3]-switch[3]
within = ((first[1]-first[0])-(switch[1]-switch[0]))*wage
print('weekly gap',gap,'within',within,'reduction %',100*(1-within/gap))
print('within range',within-wage*D('.02'),within+wage*D('.02'))
# Conditional on use of pooled baseline at each visit. Linear weekly interpolation.
annual = D(6459-4910)
for start in (4,52):
    knots = [0,4,8,12,26,39,52]
    weeks = sum(D(int(a>=start))+(int(b>=start)-int(a>=start))*D(j)/(b-a)
                for a,b in zip(knots,knots[1:]) for j in range(1,b-a+1))
    shift = weeks*wage*(first[0]-switch[0])
    radius = 1+weeks*wage*D('.01') # annual totals rounded to dollars
    print('first affected visit',start,'weeks',weeks,'annual gap',annual-shift,
          'range',annual-shift-radius,annual-shift+radius)
    assert (annual-shift+radius < 0) if start==4 else (annual-shift-radius > 0)
# Minimum population SD given missing group mean = overall baseline (Table 3).
# Allow both means to round by 0.05. Sample SD can only be larger.
floor = (D(43)/53).sqrt()*(D('13.55')-D('8.15'))
print('switch minimum SD',floor)
assert floor > D('4.125')

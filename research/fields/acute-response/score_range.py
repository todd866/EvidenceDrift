"""Metapsy depression-psyctr 92cb46f, ODC-By. Source comparisons in SCORE_RANGE.md."""
from hashlib import sha256
from pathlib import Path
from sys import argv
from math import sqrt
import pandas as pd

p = Path(argv[1])
assert sha256(p.read_bytes()).hexdigest() == '4695dcf3fb9e8852411ac53aedf592d697743b9bc081569abbe59eefd587d98d'
d = pd.read_csv(p, sep=';', decimal=',')
assert len(d) == 900 and d.study.nunique() == 480
caps = {'bdi-1':63,'bdi-2':63,'epds':30,'phq-9':27,'ces-d':60,'hads-d':21,'hdrs-17':52}
u = d.instrument.map(caps)
frames = []
for i in '12':
    triple = d[['baseline_sd_arm'+i,'sd_arm'+i,'sd_change_arm'+i]].notna().all(axis=1)
    print('complete SD triples, side',i,triple.sum())
    for t, prefix in [('baseline','baseline_'),('post','')]:
        n = d[prefix+'n_arm'+i]
        m = d[prefix+('m' if prefix else 'mean')+'_arm'+i]
        sd = d[prefix+'sd_arm'+i]
        use = u.notna() & m.notna() & sd.notna() & n.gt(1)
        assert ((m[use]>=0)&(m[use]<=u[use])&(sd[use]>=0)).all()
        # Allow ±0.5 on both mean and SD. Maximise the two factors separately.
        fail = (n-1)*(sd-.5).clip(lower=0)**2 > n*(m+.5)*(u-m+.5)
        frames.append(pd.DataFrame(dict(study=d.study, instrument=d.instrument,
                         side=i,time=t,fail=fail,n=n,mean=m,sd=sd))[use])
a = pd.concat(frames)
print('cells, study IDs, rows',len(a),a.study.nunique(),a.index.nunique())
print(a.groupby('time').fail.agg(['size','sum']))
print(a[a.fail].to_string(index=False))
print('flagged studies',a[a.fail].study.nunique())


def effect(m1,s1,n1,m2,s2,n2):
    pooled = sqrt(((n1-1)*s1**2+(n2-1)*s2**2)/(n1+n2-2))
    return (m2-m1)/pooled*(1-3/(4*(n1+n2)-9))


x = d[d.outcome_type.eq('msd')].copy()
x['recheck'] = x['.g']
for key, source in [('Boele, 2021',(7.06,5.96,51,9.63,6.71,35)),
                    ('Eseadi, 2022',(12.91,5.70,34,44.39,5.56,33))]:
    ix, = x.index[x.study.eq(key)]
    r = x.loc[ix]
    stored = effect(r.mean_arm1,r.sd_arm1,r.n_arm1,r.mean_arm2,r.sd_arm2,r.n_arm2)
    if key == 'Eseadi, 2022':
        print('rounded CSV reconstruction',stored)
        m,s,n,m2,s2,n2 = source
        assert (round(s*sqrt(n),2),round(s2*sqrt(n2),2)) == (r.sd_arm1,r.sd_arm2)
        stored = effect(m,s*sqrt(n),n,m2,s2*sqrt(n2),n2)
    assert abs(stored-r['.g']) < 1e-12
    x.loc[ix,'recheck'] = effect(*source)
    print(key,stored,effect(*source))
for s,n in [(5.70,34),(5.56,33)]:
    print('SD times sqrt(n)',s*sqrt(n))
print('study-balanced mean',x.study.nunique(),x.groupby('study')[['.g','recheck']].mean().mean())

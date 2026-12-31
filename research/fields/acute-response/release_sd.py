"""Compare Metapsy depression-psyctr CSV releases (ODC-By) in chronological order."""
import hashlib
from pathlib import Path
import sys
import pandas as pd
from math import sqrt

hashes = ['a86ceac7d1bbb9079d024576487a5888958b5188ae37f55fffc71aad25a6a7bb',
          '5ff7fd7b82ca57c85a9fb78164be8430bef4d5f5a2a70961582344f6278670c4',
          '4695dcf3fb9e8852411ac53aedf592d697743b9bc081569abbe59eefd587d98d']
frames = []
for name, digest in zip(sys.argv[1:], hashes, strict=True):
    assert hashlib.sha256(Path(name).read_bytes()).hexdigest()==digest
    d=pd.read_csv(name,sep=';',decimal=',')
    a=d[d.study.eq('Eseadi, 2018')]
    assert len(a)==1
    print(name,len(d),d.study.nunique(),a[['sd_arm1','sd_arm2','.g']].values)
    frames.append(d)
old, middle, new=frames
assert old.nlargest(3,'.g').study.tolist()==['Onyechi, 2016','Eseadi, 2018','Onyechi, 2016']
for d in (middle,new):
    assert not d.full_ref.str.contains('Onyechi|diabetic inpatients|cognitive behavioral coaching',case=False,na=False).any()
    for x,y in [(16.88,59.10),(11.15,21.27)]:
        assert not (d.mean_arm1.eq(x)&d.mean_arm2.eq(y)).any()
    for s in ('Eseadi, 2022','Victor-Aigbodion, 2023'):
        assert d.study.eq(s).any() and not old.study.eq(s).any()
    assert abs(old.loc[old.study.eq('Eseadi, 2018'),'.g'].item()/sqrt(15) -
               d.loc[d.study.eq('Eseadi, 2018'),'.g'].item())<1e-12

for extra in [['instrument','condition_arm1','condition_arm2'],['instrument'],[]]:
    keys=['study','mean_arm1','mean_arm2','n_arm1','n_arm2']+extra
    def subset(d):
        a=d[d.outcome_type.eq('msd')].dropna(subset=keys)
        return a.drop_duplicates(keys,keep=False)
    z=subset(old).merge(subset(new),on=keys,validate='1:1')
    assert z[['.g_x','.g_y']].notna().all().all()
    changed=z[(z['.g_x']-z['.g_y']).abs()>1e-9]
    assert changed.study.tolist()==['Eseadi, 2018']
    print(extra,len(z),z.study.nunique(),z['.g_x'].mean(),z['.g_y'].mean())

# Tables 2-4, first value BDI-II, second observation checklist.
for f,eta in [(.75,.09),(.03,.02),(8773.31,.99),(1480.89,.95),(7489.68,.99),(8373.42,.95)]:
    lo,hi=[v/(v+79) for v in (f-.005,f+.005)]
    print(f,eta,round(f/(f+79),6),'incompatible',hi<eta-.005 or lo>eta+.005)
for a,b,s,t in [(16.88,59.10,1.56,3.36),(9.58,59.28,2.62,3.24)]:
    print('upper treated, lower control',a+.005+6.25*(s+.005),b-.005-6.25*(t+.005))

"""Summarise all cross-rater pairings in OSF r8n2h without exporting study rows."""
import hashlib
import sys
from itertools import product
from pathlib import Path
import pandas as pd

path = Path(sys.argv[1])
assert hashlib.sha256(path.read_bytes()).hexdigest() == '404a7f8b24ea01db54d4d19fbb1a5969a9eb41d60c5c75f0048477ce535fd88a'
d = pd.read_excel(path, sheet_name='data')
key = ['study', 'trt.1', 'trt.2', 'multi_arm1', 'multi_arm2']
assert len(d) == 283 and d.study.nunique() == 91 and d.time.eq('post').all()
assert d['.g_se'].gt(0).all() and d['.g'].notna().all()
assert not d.duplicated(key + ['instrument']).any()
assert d.groupby('instrument').rating_clinician.nunique().max() == 1
groups = list(d.groupby(key, dropna=False))
assert len(groups) == 128


def audit(z):
    rows = []
    for k, g in groups:
        assert set(g.rating_clinician) == {0, 1}
        clinician = g.rating_clinician.eq(1)
        clear = g['.g'] > z*g['.g_se']
        pairs = set(product(clear[clinician], clear[~clinician]))
        label = ('mixed' if len(pairs)>1 else
                 {(True, True):'both', (False, False):'neither',
                  (True, False):'clinician', (False, True):'self'}[pairs.pop()])
        rows.append(dict(study=k[0], label=label, single=len(g)==2,
                         same=len(g[['n1','n2']].drop_duplicates())==1,
                         masked=g.loc[clinician,'blinded'].eq(1).all(),
                         general=g.target_group.eq('adul').all(),
                         gap=g.loc[clinician,'.g'].mean()-g.loc[~clinician,'.g'].mean(),
                         sign=g['.g'].min()<0<g['.g'].max()))
    out = pd.DataFrame(rows)
    out['split'] = out.label.isin(['clinician','self'])
    print('z', z)
    for name, a in [('all',out), ('equal n',out[out.same]),
                    ('one each equal n',out[out.single & out.same]),
                    ('one comparison',out[~out.study.duplicated(False)]),
                    ('masked',out[out.masked]), ('other',out[~out.masked]),
                    ('general',out[out.general]), ('specific',out[~out.general])]:
        print(name,len(a),a.label.value_counts().to_dict(),
              'study splits',a[a.split].study.nunique(), '/', a.study.nunique(),
              'sign', a.sign.sum(), 'study mean gap',round(a.groupby('study').gap.mean().mean(),3))
        if z != 1.96:
            break
    print('studies with any possible split',out[out.split | out.label.eq('mixed')].study.nunique())


for cutoff in (1.645, 1.96, 2.576):
    audit(cutoff)

for who in (0, 1):
    same_rater = [g[g.rating_clinician.eq(who)] for _, g in groups]
    pairs = [a for a in same_rater if len(a) == 2]
    print('within type', who, sum((a['.g'] > 1.96*a['.g_se']).nunique()==2
                                  for a in pairs), '/',len(pairs))

print('instrument labels by type',d.groupby('rating_clinician').instrument.nunique().to_dict())
assert d.instrument.notna().all()
print('opposite significant directions',sum(g['.g'].gt(1.96*g['.g_se']).any() and
      g['.g'].lt(-1.96*g['.g_se']).any() for _,g in groups))

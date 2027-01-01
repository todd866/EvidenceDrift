"""Retrospective comparison grid. Output is aggregate only."""
import numpy as np
import pyreadr
from hashlib import sha256
from tempfile import NamedTemporaryFile
from urllib.request import urlopen

raw = urlopen('https://raw.githubusercontent.com/cran/rbmi/master/data/antidepressant_data.rda',timeout=45).read()
assert sha256(raw).hexdigest() == 'bdad3cc1f86798171d3f069b9ec21e73dff683656eb3dcfd96c16e6c5938c036'
with NamedTemporaryFile(suffix='.rda') as f:
    f.write(raw)
    f.flush()
    df = pyreadr.read_r(f.name)['antidepressant_data']
people = []
for _,g in df.groupby('PATIENT',sort=True):
    assert g.THERAPY.nunique()==g.BASVAL.nunique()==1 and g.VISIT.is_unique
    people.append((g.THERAPY.iloc[0]=='DRUG',float(g.BASVAL.iloc[0]),
                   {int(r.VISIT):(r.PGIIMP,r.HAMDTL17) for r in g.itertuples()}))
arm = np.array([p[0] for p in people])
base = np.array([p[1] for p in people])
assert len(people)==172 and arm.sum()==84 and np.median(base)==18
pg, ham = np.array([d.get(7,(np.nan,np.nan)) for _,_,d in people],float).T
assert np.array_equal(np.isfinite(pg),np.isfinite(ham))
missing = ~np.isfinite(pg)
assert missing.sum()==43
outcomes = np.stack([pg<=2, 2*ham<=base, pg<=3]).astype(float)
assert outcomes[0,arm].sum()==29 and outcomes[0,~arm].sum()==27
names = ['active','placebo']
rules = [np.ones_like(arm),np.zeros_like(arm)]
for k in range(14,24):
    names.extend([f'high{k}',f'low{k}'])
    rules.extend([base>=k,base<k])
rules = np.stack(rules)
# Sum of arm-specific contributions to the documented response rate.
weight = np.where(arm,1/84,1/88)
match = (rules==arm)*weight
score = match*outcomes[0]
assert np.allclose(score.sum(1)[:2],[29/84,27/88])
print('apparent', names[score.sum(1).argmax()],score.sum(1).max(),score.sum(1)[:2])
rng = np.random.default_rng(20270101)
R = 2000
folds = np.empty((R,len(arm)),int)
for a in (True,False):
    ids = np.flatnonzero(arm==a)
    folds[:,ids] = rng.permuted(np.tile(np.arange(len(ids))%4,(R,1)),axis=1)
train = np.stack([folds!=j for j in range(4)],axis=1)
assert np.all(train[:,:,arm].sum(2)==63) and np.all(train[:,:,~arm].sum(2)==66)
# Integer scores share denominator 1848, giving reproducible ties.
units = (rules==arm)*np.where(arm,22,21)*outcomes[0].astype(int)
fit = train.astype(float)@units.T
chosen = fit.argmax(2)
print('chosen',dict(zip(names,np.bincount(chosen.ravel(),minlength=len(names)))))
print('mean train',fit.max(2).mean()*4/3/1848)
take = chosen[np.arange(R)[:,None],folds]
decisions = rules[take,np.arange(len(arm))]
observed = (decisions==arm)*weight
assert np.array_equal(decisions, (rules[chosen]*(~train)).any(1))
for name,y in zip(['PGI2','HAMD50','PGI3'],outcomes):
    cv = observed@y
    print(name,'rule, active, placebo',cv.mean(),*(match[:2]@y))
    for j in (0,1):
        delta = observed-match[j]
        lower = delta@y + np.minimum(delta,0)@missing
        upper = delta@y + np.maximum(delta,0)@missing
        assert np.all(lower<=delta@y) and np.all(upper>=delta@y)
        print('vs',names[j],'gain, split percentiles, mean bounds', (delta@y).mean(),
              np.quantile(delta@y,[.025,.975]),lower.mean(),upper.mean())
# A single assignment of missing outcomes across repeats, holding decisions fixed.
assert np.all(observed.sum(1)>0)
for y in outcomes:
    d = (observed-match[0]).mean(0)
    losses = np.sort(d[missing & arm])
    gain = d@y
    crosses = np.flatnonzero(gain+np.cumsum(losses)<=0)
    print('normalized rate, minimum active missing successes to erase gain',
          ((observed@y)/observed.sum(1)).mean(),int(crosses[0])+1 if crosses.size else None)
print('missing active, placebo',sum(missing & arm),sum(missing & ~arm))

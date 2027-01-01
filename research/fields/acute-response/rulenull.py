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
site=df.groupby('PATIENT',sort=True).POOLINV.first().to_numpy()
assert len(site)==172 and not df.POOLINV.isna().any() and df.groupby('PATIENT').POOLINV.nunique().max()==1
groups=np.unique(site)
print('groups',len(groups),sorted([sum(site==s) for s in groups]))
y=outcomes[0]
u=(rules==arm)*np.where(arm,22.,21.)
T=train.reshape(-1,len(arm)).astype(float)
def evaluate(Y):
    # For each partition, held-out score = full score less training score.
    full=Y@u.T
    scores=T@(Y[:,None,:]*u).reshape(-1,len(arm)).T
    scores=scores.reshape(len(T),len(Y),len(rules))
    choice=scores.argmax(2)
    held=full[np.arange(len(Y)),choice]-scores.max(2)
    high=(choice>=2)&(choice%2==0)
    low=choice%2==1
    low &= choice>=2
    return np.stack([high.all(0),low.all(0),
                     (held.sum(0)/R-full[:,0])/1848],1)
obs=evaluate(y[None,:])[0]
print('original high, low, gain',obs)
assert obs[0]==1 and np.isclose(obs[2],.08888149350649355)
# Leave out each pooled investigator in turn. Reweight the training arms.
hold=groups[:,None]==site
assert (hold.sum(0)==1).all()
n=(~hold)@arm.astype(int)
m=(~hold)@(~arm).astype(int)
fit=((~hold)*y*np.where(arm,m[:,None],n[:,None]))@(rules==arm).T
winner=fit.argmax(1)
print('group holdout choices',np.unique(np.array(names)[winner],return_counts=True))
contrib=(hold*y)@(match-match[0]).T
diff=contrib[np.arange(len(groups)),winner]
print('pooled gain, positive/negative/zero groups',diff.sum(),sum(diff>0),sum(diff<0),sum(diff==0))
for strat in (False,True):
    rng=np.random.default_rng(20270102)
    cells=[np.flatnonzero((arm==a)&(site==s if strat else True))
           for a in (False,True) for s in (groups if strat else [None])]
    results=[]
    for _ in range(100):
        Y=np.tile(y,(20,1))
        for ids in cells:
            Y[:,ids]=rng.permuted(Y[:,ids],axis=1)
            assert (Y[:,ids].sum(1)==y[ids].sum()).all()
        results.append(evaluate(Y))
    h,l,gain=np.concatenate(results).T
    print('stratified',strat,'draws',len(gain),'high, low, gain>=observed, both',
          h.sum(),l.sum(),sum(gain>=obs[2]),sum((h+l>0)&(gain>=obs[2])),
          'gain percentiles',np.quantile(gain,[.025,.5,.975]))
# Preserve severity and outcome together, swapping records into fixed arm slots
# only within pooled investigator. Test the group holdout statistic separately.
rng=np.random.default_rng(20270103)
gains=[]
for batch in range(101):
    ix=np.tile(np.arange(len(y)),(100,1))
    for row in (hold if batch else []):
        ix[:,row]=rng.permuted(ix[:,row],axis=1)
    assert (site[ix]==site).all()
    Y=y[ix]
    A=(rules[:,ix].transpose(1,0,2)==arm)*Y[:,None,:]
    counts=hold.astype(float)@A.transpose(0,2,1)
    byarm=hold.astype(float)@(A*arm).transpose(0,2,1)
    pl=counts-byarm
    scores=(byarm.sum(1,keepdims=True)-byarm)*m[None,:,None]+(pl.sum(1,keepdims=True)-pl)*n[None,:,None]
    ch=scores.argmax(2)
    val=byarm*22+pl*21
    if batch == 0:
        assert np.array_equal(ch[0],winner)
        assert np.allclose((val[0,np.arange(len(groups)),ch[0]]-val[0,:,0])/1848,diff)
        continue
    gains.extend((np.take_along_axis(val,ch[:,:,None],axis=2)[:,:,0]-val[:,:,0]).sum(1))
gains=np.array(gains)
print('group null >= observed',sum(gains>=round(1848*diff.sum())),len(gains),np.quantile(gains/1848,[.025,.5,.975]))
print('at least 19 by arm',sum(arm&(base>=19)),sum(~arm&(base>=19)))
# Same holdout statistic, shuffling documented success within group and arm.
rng=np.random.default_rng(20270104)
gains=[]
for _ in range(100):
    Y=np.tile(y,(100,1))
    for ids in cells:
        Y[:,ids]=rng.permuted(Y[:,ids],axis=1)
    scores=((~hold)*np.where(arm,m[:,None],n[:,None]))@(Y[:,None,:]*(rules==arm)).transpose(0,2,1)
    ch=scores.argmax(2)
    val=hold.astype(float)@(Y[:,None,:]*u).transpose(0,2,1)
    gains.extend((np.take_along_axis(val,ch[:,:,None],axis=2)[:,:,0]-val[:,:,0]).sum(1))
print('group outcome shuffle >= observed',sum(np.array(gains)>=round(1848*diff.sum())),len(gains))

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
labels, denom, numer = [], [], []
for visit in (4,5,6,7):
    pg,ham = np.array([d.get(visit,(np.nan,np.nan)) for _,_,d in people],float).T
    for outcome,score,cuts in [('PGI',pg,(1,2,3)),('HAMD',100*(1-ham/base),(30,50,70))]:
        for cut in cuts:
            success = score<=cut if outcome=='PGI' else 100*ham<=(100-cut)*base
            for split in range(14,24):
                mask = np.array([(arm==a)&((base>=split)==h)&np.isfinite(score)
                                 for h in (True,False) for a in (True,False)])
                if mask.sum(axis=1).min()<10:
                    continue
                labels.append((visit,outcome,cut,split))
                denom.extend(mask)
                numer.extend(mask & success)
denom,numer = np.array(denom,float).T,np.array(numer,float).T


def estimates(counts):
    size = counts@denom
    valid = (size>0).all(axis=1)
    p = ((counts[valid]@numer)/size[valid]).reshape((-1,len(labels),4))
    return (p[:,:,0]-p[:,:,1])-(p[:,:,2]-p[:,:,3])


obs = estimates(np.ones((1,len(arm))))[0]
target = labels.index((7,'PGI',2,18))
assert np.isclose(obs[target],(19/36-6/30)-(10/28-21/35))
print('Grid size',len(obs),'target',obs[target],'largest absolute',labels[np.argmax(abs(obs))],max(abs(obs)))
for label,v in zip(labels,obs):
    if label[3]==18:
        print(label,round(100*v,2))
rng = np.random.default_rng(20270103)
errors = []
for _ in range(100):
    count = np.zeros((500,len(arm)))
    for a in (False,True):
        n = int((arm==a).sum())
        count[:,arm==a] = rng.multinomial(n,np.full(n,1/n),size=len(count))
    errors.append(estimates(count)-obs)
err = np.vstack(errors)
print('valid draws',len(err))
for name, ix in [
    ('one',[target]),
    ('PGI2 visit7',[i for i,l in enumerate(labels) if l[:3]==(7,'PGI',2)]),
    ('PGI',[i for i,l in enumerate(labels) if l[1]=='PGI']),
    ('all',list(range(len(labels))))]:
    maximum = np.max(abs(err[:,ix]),axis=1)
    radius = np.quantile(maximum,.95)
    print(name,len(ix),'radius, target band, fraction reaching target',
          radius,obs[target]-radius,obs[target]+radius,np.mean(maximum>=abs(obs[target])))

# Alternative: scale each coordinate by its across-draw standard deviation.
sd = err.std(axis=0,ddof=1)
assert min(sd)>0
scaled = np.max(abs(err/sd),axis=1)
r = np.quantile(scaled,.95)*sd[target]
print('scaled full band',obs[target]-r,obs[target]+r)
print('target rank',1+sum(abs(obs)>abs(obs[target])))

# Separate descriptive linear model for week-six HAMD17 improvement.
# No cut on either baseline or improvement. HC3 normal interval.
week6 = np.array([d.get(7,(np.nan,np.nan))[1] for _,_,d in people],float)
keep = np.isfinite(week6)
x = np.column_stack([np.ones(len(base)),arm,base-18,arm*(base-18)])[keep]
y = (base-week6)[keep]
assert len(y)==129 and np.linalg.matrix_rank(x)==4
inv = np.linalg.inv(x.T@x)
coef = inv@x.T@y
leverage = ((x@inv)*x).sum(axis=1)
resid = (y-x@coef)/(1-leverage)
sandwich = inv@(x.T@(resid[:,None]**2*x))@inv
se = np.sqrt(sandwich[-1,-1])
print('continuous interaction, HC3 normal limits',coef[-1],coef[-1]-1.96*se,coef[-1]+1.96*se)
for cut in [15,18,21]:
    print('fitted gain at',cut,coef[1]+(cut-18)*coef[-1])

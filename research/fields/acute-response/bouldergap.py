"""IRW v10.0 mirror of Zenodo 5645184. Python 3.11+ with NumPy and curl, aggregate output."""
from hashlib import sha256
from collections import Counter, defaultdict
from subprocess import check_output
import csv
from fractions import Fraction as F
import numpy as np

scores = defaultdict(dict)
arms = {}
for scale, items, maximum in [('madrs',10,6), ('phq9',9,3)]:
    url = ('https://redivis.com/api/v1/tables/datapages.item_response_warehouse_6:'
           'v10_0.luttenberger_2021_'+scale+'/rows?format=csv')
    raw = check_output(['curl','-fsSL','--max-time','35',url])
    reader = csv.DictReader(raw.decode('utf-8-sig').splitlines())
    groups = defaultdict(dict)
    for row in reader:
        i = row['id']
        if not i or arms.setdefault(i, row['treat']) != row['treat']:
            raise ValueError('inconsistent participant linkage')
        wave = int(row['wave'])
        group = groups[i,wave]
        if row['resp']:
            assert row['item'] not in group
            group[row['item']] = int(row['resp'])
    print(scale, Counter((t,len(g)) for (i,t),g in groups.items()), Counter(arms.values()))
    for (i,t),g in groups.items():
        if len(g) == items:
            assert all(0 <= x <= maximum for x in g.values())
            scores[i][scale,t] = sum(g.values())

# Pin the multiset of paired complete scale totals, independent of IDs and row order.
canonical = sorted((arms[i], sorted(v.items())) for i,v in scores.items())
if sha256(repr(canonical).encode()).hexdigest() != 'f65d4a26e7eedc37e232562149d163f20f12ab0583a186d99fa5fb8ed1505aee':
    raise ValueError('check the source version or numeric representation')
assert Counter(arms.values()) == {'1':79, '0':77}


def classify(i, t, pct):
    if any((s,t) not in scores[i] for s in ('madrs','phq9')):
        return 'missing'
    m,p = [100*scores[i][s,t] <= (100-pct)*scores[i][s,2] for s in ('madrs','phq9')]
    return ('both' if p else 'M') if m else ('P' if p else 'neither')



ids = sorted(i for i in scores if classify(i,3,50) != 'missing')
seen = np.array([classify(i,4,50) != 'missing' for i in ids])
assert len(ids) == 140 and seen.sum() == 119
base = np.array([[scores[i][s,2] for s in ('madrs','phq9')] for i in ids])
post = np.array([[scores[i][s,3] for s in ('madrs','phq9')] for i in ids])
assert np.all(base > 0)
change = 1-post/base
avg = change.mean(axis=1)
diff = change[:,0]-change[:,1]
arm = np.array([int(arms[i]) for i in ids])
core = np.column_stack((arm, base, avg))
disagree = (change[:,0] >= .5) != (change[:,1] >= .5)
assert disagree.sum() == 23


def prob(x, y, train, test, penalty):
    # Ridge logistic regression. Centre and scale within each training fold.
    z = (x-x[train].mean(axis=0))/x[train].std(axis=0)
    z = np.column_stack((np.ones(len(x)),z))
    a = z[train]
    b = np.zeros(a.shape[1])
    ridge = np.diag([0]+[penalty]*(len(b)-1))
    for _ in range(60):
        p = 1/(1+np.exp(-a@b))
        delta = np.linalg.solve((a.T*(p*(1-p)))@a + ridge,
                                a.T@(p-y[train]) + ridge@b)
        b -= delta
        if np.max(abs(delta)) < 1e-9:
            return 1/(1+np.exp(-z[test]@b))
    raise ArithmeticError('fit did not converge')


def predict(x,y,penalty):
    predictions = np.empty(len(ids))
    for i in np.flatnonzero(seen):
        train = seen.copy()
        train[i] = False
        predictions[i] = prob(x,y,train,i,penalty)
    predictions[~seen] = prob(x,y,seen,~seen,penalty)
    return predictions


def evaluate(cut,penalty,nonlinear=False):
    y = np.array([float(classify(i,4,cut)=='both') if known else np.nan
                  for i,known in zip(ids,seen)])
    x = np.column_stack((core,avg**2)) if nonlinear else core
    ref = predict(x,y,penalty)
    print('cut, penalty, quadratic, reference Brier',cut,penalty,nonlinear,
          round(np.nanmean((ref-y)**2),6))
    high = (4*post[:,0] <= base[:,0]) != (4*post[:,1] <= base[:,1])
    assert high.sum() == 14
    for name,extra in [('cross50',disagree),('cross75',high),('magnitude',abs(diff)),('signed',diff),
                       ('both gaps',np.column_stack((abs(diff),diff)))]:
        pred = predict(np.column_stack((x,extra)),y,penalty)
        delta = (pred-y)**2-(ref-y)**2
        if penalty == 1 and not nonlinear and name == 'cross50':
            # Same subgroup as the descriptive comparison, using the full-cohort fits.
            at_least_one = (2*post <= base).any(axis=1)
            for group in (at_least_one & ~disagree, disagree, at_least_one):
                ok = group & seen
                print('subgroup n, observed, predicted reference, Brier change',
                      ok.sum(), y[ok].mean(), ref[ok].mean(), delta[ok].mean())
        # Hold all predictions fixed. Each missing person has two possible losses.
        missing = np.array([((pred-v)**2-(ref-v)**2)[~seen] for v in (0,1)])
        bounds = [(np.nansum(delta)+fn(missing,axis=0).sum())/len(ids)
                  for fn in (np.min,np.max)]
        # Verify endpoints by assigning the labels explicitly.
        for j,choose in enumerate((np.argmin,np.argmax)):
            complete = y.copy()
            complete[~seen] = choose(missing,axis=0)
            assert np.isclose(bounds[j],np.mean((pred-complete)**2-(ref-complete)**2))
        print(name, 'Brier, change, bounds', np.round(
            [np.nanmean((pred-y)**2),np.nanmean(delta),*bounds],6))


for cut in (50,75):
    for penalty in (1, .1, 10):
        evaluate(cut,penalty)
    evaluate(cut,1,True)

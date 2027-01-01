"""IRW v10.0 mirror of Zenodo 5645184. Python 3.11+ and curl, aggregate output."""
from hashlib import sha256
from collections import Counter, defaultdict
from subprocess import check_output
import csv
from fractions import Fraction as F
from statistics import mean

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



def outcome(ids, threshold):
    counts = Counter(classify(i,4,threshold) for i in ids)
    lower = F(counts['both'], len(ids))
    upper = lower + F(counts['missing'], len(ids))
    return counts, lower, upper


for pct in (75,50):
    groups = {k:[i for i in scores if classify(i,3,pct)==k] for k in ('both','M','P','neither')}
    assert sum(map(len,groups.values())) == 140
    print("week 10 cutoff", pct)
    if pct == 75:
        for k in ('M','P'):
            assert len(groups[k]) == 7 and not outcome(groups[k],75)[0]['missing']
            for s in ('madrs','phq9'):
                print(k,s,"mean baseline, week 10, year",
                      [round(mean(scores[i][s,t] for i in groups[k]),2) for t in (2,3,4)])
    for target in (75,50):
        print("one-year cutoff", target)
        for k,ids in groups.items():
            count, lo, hi = outcome(ids,target)
            print(k,len(ids),[count[c] for c in ('both','M','P','neither','missing')],lo,hi)
        _, a,b = outcome(groups['both'],target)
        _, c,d = outcome(groups['M']+groups['P'],target)
        print("both minus exactly one, possible gaps",a-d,b-c)
        if (pct,target)==(50,50):
            assert a-d == F(5,46)
        if (pct,target)==(75,75):
            assert (a-d,b-c) == (-F(1,28),F(11,84))

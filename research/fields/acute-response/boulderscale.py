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

def analysis(weeks):
    ids = [i for i in scores if all((s,t) in scores[i] for s in ('madrs','phq9') for t in weeks)]
    arms2 = [[i for i in ids if arms[i]==a] for a in ('1','0')]
    print(weeks, list(map(len, arms2)))
    def change(i,s,t):
        return 1-F(scores[i][s,t],scores[i][s,2])
    for t in weeks:
        for pct in [50,75]:
            counts = []
            for group in arms2:
                a,b=[{i for i in group if change(i,s,t)>=F(pct,100)} for s in ('madrs','phq9')]
                counts.append((len(a),len(b),len(a&b),len(a^b)))
            diffs = [100*(F(a,len(arms2[0]))-F(b,len(arms2[1]))) for a,b in zip(*counts)]
            if weeks == [3] and pct == 75:
                assert counts == [(12,12,7,10), (7,7,5,4)]
            print(t,pct,counts,[round(float(d),2) for d in diffs[:2]+[diffs[0]-diffs[1]]])
        def rates(s):
            return [mean(max(F(0),change(i,s,t)) for i in g) for g in arms2]
        m,p=rates('madrs'),rates('phq9')
        print('integral',round(float(100*(m[0]-m[1]-p[0]+p[1])),3))
    if len(weeks)==2:
        for group in arms2:
            joint=[{i for i in group if all(change(i,s,t)>=F(1,2) for s in ('madrs','phq9'))} for t in weeks]
            check = len(joint[0]),len(joint[1]),len(set.intersection(*joint))
            assert check == ((20,22,14) if len(group)==66 else (13,14,4))
            print('crosscheck',check)


analysis([3])
analysis([4])
analysis([3,4])

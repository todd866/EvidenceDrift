"""Aggregate sensitivity calculations for the two secondary binary endpoints."""
from math import erfc, sqrt
from fractions import Fraction as Q
from itertools import product
from urllib.request import urlopen
import json


def raw(a,n,b,m,reported):
    u,v = a/n,b/m
    d = u-v
    se = sqrt(u*(1-u)/n + v*(1-v)/m)
    ci = tuple(round(100*x,1) for x in (d,d-1.96*se,d+1.96*se))
    print('Unadjusted percentage points, limits, Wald p',ci,erfc(abs(d/se)/sqrt(2)))
    assert ci == reported


with urlopen('https://clinicaltrials.gov/api/v2/studies/NCT03866174',timeout=45) as f:
    trial = json.load(f)
results = trial['resultsSection']
flow = results['participantFlowModule']
started, = [m for m in flow['periods'][0]['milestones'] if m['type']=='STARTED']
sizes = {m['groupId']:int(m['numSubjects']) for m in started['achievements']}
assert [sizes[g['id']] for g in flow['groups']]==[51,53]
assert [g['title'] for g in flow['groups']]==['Psilocybin','Niacin']
for label,counts,interval,p in [('Response',(20,5),(30.3,13.5,47.1),'0.002'),
                                ('Remission',(12,4),(15.9,1.0,30.8),'0.051')]:
    e, = [o for o in results['outcomeMeasuresModule']['outcomeMeasures']
          if o['title'].startswith('Sustained Depressive Symptom '+label)]
    ids = [g['id'] for g in e['groups']]
    assert [g['title'] for g in e['groups']]==['Psilocybin','Niacin']
    def values(rows):
        lookup = {row['groupId']:int(row['value']) for row in rows}
        return tuple(lookup[i] for i in ids)
    n,m = values(e['denoms'][0]['counts'])
    assert (n,m)==(48,44)
    cat, = [c for c in e['classes'][0]['categories'] if c['title'].lower()=='sustained '+label.lower()]
    a,b = values(cat['measurements'])
    assert (a,b)==counts and e['analyses'][0]['pValue']==p
    print(label,'registry logistic p',p)
    raw(a,n,b,m,interval)
    diffs = {(x,y):Q(a+x,51)-Q(b+y,53) for x,y in product(range(4),range(10))}
    print('outer bounds in points',*(float(100*op(diffs.values())) for op in (min,max)))
    flips = [k for k,d in diffs.items() if d<=0]
    assert flips == ([] if label=='Response' else [(0,9)])
    print('nonpositive aggregates',flips)
# Per-protocol remission numbers from JAMA Results, not an extra trial.
raw(12,44,3,36,(18.9,3.0,34.9))

"""Read aggregate registry results from stdin. Join by arm title, never row position."""
import json,sys
from fractions import Fraction as F
r=json.load(sys.stdin)
assert r['protocolSection']['identificationModule']['nctId']=='NCT02946255'
s=r['resultsSection']
o,=[m for m in s['outcomeMeasuresModule']['outcomeMeasures'] if m['title']=='Hospitalizations and Emergency Room Visits']
a=s['adverseEventsModule']
ip,=[m for m in a['seriousEvents'] if m['term']=='Hospitalizations (Inpatient)']
def by_id(items,key,value):
    d={m[key]:m[value] for m in items}
    assert len(d)==len(items)
    return d
def counts(label):
    cls,=[c for c in o['classes'] if c['title']==label]
    return by_id(cls['categories'][0]['measurements'],'groupId','value')
def decode(n,p):
    k,=[i for i in range(n+1) if abs(F(100*i,n)-F(p))<=F(1,20)]
    return k
den=by_id(o['denoms'][0]['counts'],'groupId','value')
ids=by_id(a['eventGroups'],'title','id')
risk=by_id(ip['stats'],'groupId','numAtRisk')
affected=by_id(ip['stats'],'groupId','numAffected')
flow=s['participantFlowModule']
started,=[m for m in flow['periods'][0]['milestones'] if m['type']=='STARTED']
initial=by_id(started['achievements'],'groupId','numSubjects')
fg=by_id(flow['groups'],'title','id')
rows={}
for g in o['groups']:
    title=g['title']
    i,j=g['id'],ids[title]
    n=int(den[i])
    assert risk[j]==n
    h,e=[decode(n,counts(k)[i]) for k in ('Hospitalizations','Emergency Room Visits')]
    rows[title]=int(initial[fg[title]]),n,h,e,affected[j]
    print(title,rows[title])
assert sorted(rows.values())==[(23,22,3,3,10),(41,41,5,3,13),(46,44,3,4,11)]
for k in (2,4):
    _,n,*_=rows['Welcome Basket (WB)']
    t=rows['Welcome Basket (WB)'][k]
    m,d=rows['Treatment As Usual'][:2]
    c=rows['Treatment As Usual'][k]
    print('full vs usual, risk difference pp',100*(t/n-c/d))
    print('all assignments to two absent controls', [100*(t/n-(c+i)/m) for i in range(m-d+1)])

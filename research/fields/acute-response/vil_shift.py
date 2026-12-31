"""PMC5540350 Tables 3-5. Verify arm sizes against registered adverse event groups."""
import json, sys
from pathlib import Path
from urllib.request import urlopen
trials={'01629966':[221,227,225],'01766401':[198,200],'01844115':[202,202]}
for key,expected in trials.items():
    n='NCT'+key
    if len(sys.argv)>1:
        t=json.loads((Path(sys.argv[1])/(n+'.json')).read_bytes())
    else:
        with urlopen('https://clinicaltrials.gov/api/v2/studies/'+n) as f:
            t=json.load(f)
    assert t['protocolSection']['identificationModule']['nctId']==n
    groups=t['resultsSection']['adverseEventsModule']['eventGroups']
    assert groups[0]['title']=='Placebo'
    assert [g['seriousNumAtRisk'] for g in groups]==expected
assert sum(x[0] for x in trials.values())==621
assert sum(sum(x[1:]) for x in trials.values())==854

# Specific ideation codes, post-baseline assessed, behavior total, categories
# 6-10, then two disjoint baseline strata by worst category (none, ideas, behavior).
data={
 'MDD placebo':(5,765,28,[1,11,13,3,0],[508,59,5],[54,107,3]),
 'MDD active':(3,1056,22,[3,8,8,3,0],[747,78,2],[69,116,2]),
 'GAD placebo':(2,618,8,[0,2,6,0,0],[545,36,5],[7,15,2]),
 'GAD active':(3,846,10,[0,2,6,2,0],[742,35,11],[17,19,2])}
for k,(coded,n,b,categories,zero,ideas) in data.items():
    assert sum(categories)==b and sum(zero+ideas)<=n
    lower=zero[2]+ideas[2]
    upper=lower+n-sum(zero+ideas)
    print(k,'reported',b,'feasible',lower,upper,'shifts without code >=',zero[1]-coded)
    assert (lower<=b<=upper)==(k!='GAD active')
for diagnosis in ['MDD','GAD']:
    pair=[d for k,d in data.items() if k.startswith(diagnosis)]
    onset=sum(d[4][1] for d in pair)
    print(diagnosis,onset-sum(d[0] for d in pair),'of',onset)
# Largest integer compatible with rounded whole percentages at any
# denominator up to the study safety population, ties admitted.
def cap(p,n):
    return n*(2*p+1)//200
assert (22+cap(8,198)+11,30+cap(6,200)+16)==(49,59)
print('ideation ceiling vs reported',49,58,59,65)

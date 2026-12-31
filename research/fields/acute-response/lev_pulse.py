"""Rebuild six Table 3 rows from four registry flows and Montgomery Table 3."""
from math import log, exp, sqrt
import json, sys
from pathlib import Path
from urllib.request import urlopen
from collections import defaultdict
events=['Heart rate increased','Tachycardia','Dry mouth','Insomnia','Nausea','Headache']
series=defaultdict(list)
for key in ['00969709','01377194','00969150','01034462']:
    name='NCT'+key
    if len(sys.argv)>1:
        t=json.loads((Path(sys.argv[1])/(name+'.json')).read_bytes())
    else:
        with urlopen('https://clinicaltrials.gov/api/v2/studies/'+name) as f:
            t=json.load(f)
    assert t['protocolSection']['identificationModule']['nctId']==name
    a=t['resultsSection']['adverseEventsModule']
    control,*active=a['eventGroups']
    assert control['title']=='Placebo'
    for e in a['otherEvents']:
        term=e['term']
        if term not in events:continue
        byid={x['groupId']:x['numAffected'] for x in e['stats']}
        def cell(g):return byid[g['id']],g['otherNumAtRisk']
        series[term].append(([cell(g) for g in active],cell(control)))
for term,x,y in zip(events[1:],[19,23,15,58,64],[3,14,16,31,51]):
    series[term].append(([(x,278)],(y,279)))

def combine(arms):return tuple(map(sum,zip(*arms)))

def analyse(s,rd=False,force_random=False):
    total=combine(s)
    if rd:
        w=[n*m/(n+m) for a,n,b,m in s]
        effects=[a/n-b/m for a,n,b,m in s]
        v=[a*(n-a)/n**3+b*(m-b)/m**3 for a,n,b,m in s]
        theta=sum(t*u for t,u in zip(effects,w))/sum(w)
        se=sqrt(sum(z*u*u for z,u in zip(v,w)))/sum(w)
        link=lambda x:x
    else:
        s=[(a+.5,n+1,b+.5,m+1) if min(a,b)==0 else (a,n,b,m) for a,n,b,m in s]
        effects=[log((a/n)/(b/m)) for a,n,b,m in s]
        v=[1/a-1/n+1/b-1/m for a,n,b,m in s]
        l=sum(a*m/(n+m) for a,n,b,m in s)
        r=sum(b*n/(n+m) for a,n,b,m in s)
        theta=log(l/r)
        se=sqrt(sum(((a+b)*n*m/(n+m)**2-a*b/(n+m)) for a,n,b,m in s)/(l*r))
        link=exp
    q=sum((e-theta)**2/z for e,z in zip(effects,v))
    df=len(s)-1
    i2=max(0,1-df/q)
    if i2>=.5 or force_random:
        w=[1/z for z in v]
        tau=(q-df)/(sum(w)-sum(x*x for x in w)/sum(w))
        w=[1/(z+tau) for z in v]
        theta=sum(e*u for e,u in zip(effects,w))/sum(w)
        se=1/sqrt(sum(w))
    return total,[round(link(theta+i*1.96*se),4) for i in (0,-1,1)],round(100*i2,1)

# Published point, interval limits, heterogeneity percent.
published=[(.06,.04,.09,33),(3.12,1.50,6.47,43),(1.40,1.11,1.76,25),
           (1.22,.86,1.73,0),(3.80,2.47,5.83,62),(1.40,1.18,1.66,0)]
for term,target in zip(events,published):
    dupe=[(*arm,*c) for arms,c in series[term] for arm in arms]
    unique=[(*combine(arms),*c) for arms,c in series[term]]
    if term==events[0]:
        assert all(a*m>b*n for a,n,b,m in dupe)
        assert combine(unique)==(79,1088,7,544)
        assert combine(dupe)==(79,1088,13,1082)
    else:
        # Investigate the tachycardia model separately. The stated rule
        # chooses fixed effects, while the published numbers fit random.
        _,result,i2=analyse(dupe,force_random=term=='Tachycardia')
        assert all(abs(x-y)<.005 for x,y in zip(result,target)) and round(i2)==target[3]
        if term=='Tachycardia':print('random sensitivity',result)
    for rd in ([True,False] if term==events[0] else [False]):
        print(term,'RD' if rd else 'RR',analyse(dupe,rd),analyse(unique,rd))

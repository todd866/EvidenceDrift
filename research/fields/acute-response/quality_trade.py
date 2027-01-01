"""Registry screen and matched descriptive contrasts. Python 3.12 and SciPy."""
from collections import Counter
from decimal import Decimal
from hashlib import sha256
from statistics import mean
import json
import re
from urllib.parse import urlencode
from urllib.request import urlopen
from scipy.stats import fisher_exact

API='https://clinicaltrials.gov/api/v2/'
DEP=r'madrs|montgomery|ham.?d|hamilton.*depress|HDRS'
QOL=r'quality of life|Q.?LES|QOL|EQ.?5D|EuroQoL|SF.?36|SF.?12'
QLES=r'enjoyment|Q.?LES|overall quality of life'
SDS=r'\bSDS\b|sheehan disab'
SELF=r'\bPHQ.?9|patient health questionnaire.{0,15}9|\bBDI|beck depression|QIDS.?SR|quick inventory.*self.?report|CES.?D|Zung'
PG=r'\b(?:PGI|PGIC|PGII|PGIS|PGIIM|PGIA|PGICH|PGIIMPROVEMENT)\b|(?:patient|subject|participant|self)[^a-z]{0,5}(?:(?:rated|reported|s|of|the|on|based|evaluation|assessment)[^a-z]{1,4}){0,4}global (?:impression|assess|rating|eval|improvement|change)'


def get(url):
    return json.load(urlopen(url,timeout=100))


def fetch(**args):
    args.update(pageSize=1000,countTotal='true')
    found={}
    while True:
        d=get(API+'studies?'+urlencode(args))
        for s in d['studies']:
            key=s['protocolSection']['identificationModule']['nctId']
            assert key not in found
            found[key]=s
        if 'nextPageToken' not in d:
            assert len(found)==d['totalCount']
            return found
        args['pageToken']=d['nextPageToken']


def eligible(s):
    p=s['protocolSection']
    a=p.get('armsInterventionsModule',{})
    return (p.get('designModule',{}).get('designInfo',{}).get('allocation')=='RANDOMIZED' and
            any(i.get('type')=='DRUG' for i in a.get('interventions',[])) and
            any(i.get('type')=='PLACEBO_COMPARATOR' for i in a.get('armGroups',[])))


def measures(s,pattern):
    return [o for o in s['resultsSection'].get('outcomeMeasuresModule',{}).get('outcomeMeasures',[])
            if o.get('reportingStatus')=='POSTED' and re.search(pattern,o['title'],re.I)]


def primary(s):
    return [o for o in measures(s,DEP) if o['type']=='PRIMARY']


def cells(o):
    row=o['classes'][0]['categories'][0]['measurements']
    assert [m['groupId'] for m in row]==[g['id'] for g in o['groups']]
    return [Decimal(m['value']) for m in row]


def count(seq, group):
    return int(next(i['numSubjects'] for i in seq if i['groupId']==group))


def withdrawal(s,k,titles):
    if k in ('NCT00406848','NCT04479852'):
        return None  # longer overall phase or no reasons
    period,start={'NCT00797966':(1,0),'NCT01173601':(1,1),'NCT01185340':(1,1),
                  'NCT01187407':(1,1),'NCT01436149':(1,1)}.get(k,(0,0))
    f=s['resultsSection']['participantFlowModule']
    p=f['periods'][period]
    m=next(m for m in p['milestones'] if m['type']=='STARTED')
    ae=next(d for d in p['dropWithdraws'] if d['type']=='Adverse Event')
    done=next(m for m in p['milestones'] if m['type']=='COMPLETED')
    out=[]
    for j,title in enumerate(titles):
        g=f['groups'][start+j]
        assert ('placebo' in title.lower())==('placebo' in g['title'].lower())
        n=count(m['achievements'],g['id'])
        e=count(ae['reasons'],g['id'])
        lost=n-count(done['achievements'],g['id'])
        assert 0<=e<=lost<=n
        out.append((e,n,lost))
    return out


stamp=get(API+'version')['dataTimestamp']
records=fetch(**{'query.cond':'Major Depressive Disorder','query.term':'AREA[HasResults]true',
    'fields':'NCTId,Condition,DesignAllocation,InterventionType,ArmGroupType,LeadSponsorClass,OutcomeMeasureTitle,OutcomeMeasureReportingStatus,OutcomeMeasureType'})
frame={k:s for k,s in records.items() if eligible(s)}
assert sha256('\n'.join(sorted(frame)).encode()).hexdigest()=='78e76ccb4c835ebe5a36fb0c0bb182199db196fbdaf0cf525b57e2564ecf0461', 'Review changed registry frame before applying manual phase maps'
pool={k:s for k,s in frame.items() if measures(s,DEP)}
print(stamp,len(records),len(frame),len(pool))
broad=set()
for label,pattern in [('global',PG),('symptoms',SELF),('disability',SDS),('quality',QOL)]:
    ids={k for k,s in pool.items() if measures(s,pattern)}
    broad.update(ids)
    print(label,len(ids),'primary',sum(any(o['type']=='PRIMARY' for o in measures(pool[k],pattern)) for k in ids))
print('union',len(broad))
for industry in (True,False):
    strata={k for k,s in pool.items() if (s['protocolSection']['sponsorCollaboratorsModule']['leadSponsor']['class']=='INDUSTRY')==industry}
    print('industry',industry,len(strata&broad),len(strata))
exact={k for k,s in pool.items() if any(c.lower() in ('major depressive disorder','depressive disorder, major','major depressive disorder (mdd)') for c in s['protocolSection']['conditionsModule']['conditions'])}
print('literal MDD subset',len(exact),len(exact&broad))
for ind in (True,False):
    stratum={k for k in exact if (pool[k]['protocolSection']['sponsorCollaboratorsModule']['leadSponsor']['class']=='INDUSTRY')==ind}
    print('literal industry',ind,len(stratum&broad),len(stratum))
hits={k for k,s in pool.items() if measures(s,QLES)}
ids=sorted(k for k in hits if primary(pool[k]))
assert set(ids)-exact=={'NCT03249376'}
print('QLES',len(hits),len(ids),'excluded',sorted(hits-set(ids)))
docs=fetch(**{'query.id':','.join(ids),'fields':'NCTId,OutcomeMeasure,ParticipantFlowModule'})
assert sorted(docs)==ids
signs=Counter()
harms=Counter()
high=[]
by_trial={}
for k in ids:
    s=docs[k]
    x,=primary(s)
    y=measures(s,QLES)[0]
    assert not re.search('item 1[56]',y['title'],re.I)
    titles=[g['title'] for g in x['groups']]
    assert titles==[g['title'] for g in y['groups']]
    p,=[i for i,t in enumerate(titles) if 'placebo' in t.lower()]
    a,b=cells(x),cells(y)
    f=withdrawal(s,k,titles)
    if f:
        active=[row for j,row in enumerate(f) if j!=p]
        e,n,l=map(sum,zip(*active))
        z,m,r=f[p]
        by_trial[k]=(e/n-z/m,l/n-r/m,(l-e)/n-(r-z)/m)
    for i,title in enumerate(titles):
        if i==p:
            continue
        dx,dy=a[p]-a[i],b[i]-b[p]
        label=('+' if dx>0 else '-' if dx<0 else '0')+('+' if dy>0 else '-' if dy<0 else '0')
        signs[label]+=1
        if f:
            e,n,_=f[i]
            z,m,_=f[p]
            harms[label,'higher' if e*m>z*n else 'other']+=1
            if title=='4 mg BID TC-5214':
                high.append((e,n,z,m))
        print(k,title[:22],dx,dy,(f[i],f[p]) if f else 'unmatched')
    if k in ('NCT01153347','NCT01197508'):
        e,n,z,m=high[-1]
        assert p==3 and titles[2]=='4 mg BID TC-5214'
        for o in measures(s,QLES):
            t=o['analyses'][-1]
            assert t['groupIds']==[o['groups'][i]['id'] for i in [2,3]]
            c=o['denoms'][0]['counts']
            assert [i['groupId'] for i in c]==[g['id'] for g in o['groups']]
            b=int(c[2]['value'])
            print('high dose',t['paramValue'],t['pValue'],[i['value'] for i in c][2:],
                  'possible withdrawal overlap',max(0,b+e-n),min(b,e))
print(signs,harms)
assert len(high)==2
for e,n,z,m in high+[tuple(map(sum,zip(*high)))]:
    print(e,n,z,m,'difference pp',round(100*(e/n-z/m),2),'RR',round(e*m/(n*z),3),
          'Fisher',fisher_exact([[e,n-e],[z,m-z]]).pvalue)
assert len(by_trial)==11
for label,exclude in [('all',set()),('literal',{'NCT03249376'}),('literal omit TC',{'NCT03249376','NCT01153347','NCT01197508','NCT01157078','NCT01180400'}),('omit fixed',{'NCT01153347','NCT01197508'}),
                      ('omit TC',{'NCT01153347','NCT01197508','NCT01157078','NCT01180400'})]:
    rows=[v for k,v in by_trial.items() if k not in exclude]
    print(label,len(rows),'AE, all, remaining',[(sum(d>0 for d in col),round(100*mean(col),3)) for col in zip(*rows)])
for k,v in by_trial.items():
    print(k,*(round(100*d,2) for d in v))
assert stamp==get(API+'version')['dataTimestamp']

"""Live ClinicalTrials.gov v2 screen with cohort fingerprints and source checks."""
import json
import re
from hashlib import sha256
from urllib.parse import urlencode
from urllib.request import urlopen

API='https://clinicaltrials.gov/api/v2/'
PG=r'\b(?:PGI|PGIC|PGII|PGIS|PGIIM|PGIA|PGICH|PGIIMPROVEMENT)\b|(?:patient|subject|participant|self)[^a-z]{0,5}(?:(?:rated|reported|s|of|the|on|based|evaluation|assessment)[^a-z]{1,4}){0,4}global (?:impression|assess|rating|eval|improvement|change)'
CG=r'\bCGI\b|clinical global impression'
DEP=r'madrs|montgomery|ham.?d|hamilton.*depress|HDRS'


def get(url):
    with urlopen(url,timeout=80) as r:
        return json.load(r)


def fetch(params):
    records={}
    while True:
        data=get(API+'studies?'+urlencode(params))
        for s in data['studies']:
            k=s['protocolSection']['identificationModule']['nctId']
            assert k not in records
            records[k]=s
        if not data.get('nextPageToken'):
            assert len(records)==data['totalCount']
            return records
        params['pageToken']=data['nextPageToken']


def eligible(s):
    p=s['protocolSection']
    a=p.get('armsInterventionsModule',{})
    return (p.get('designModule',{}).get('designInfo',{}).get('allocation')=='RANDOMIZED' and
            any(i.get('type')=='DRUG' for i in a.get('interventions',[])) and
            any(i.get('type')=='PLACEBO_COMPARATOR' for i in a.get('armGroups',[])))


def outcomes(s):
    return s.get('resultsSection',{}).get('outcomeMeasuresModule',{}).get('outcomeMeasures',[])


stamp=get(API+'version')['dataTimestamp']
print(stamp)
all_studies=fetch({'query.cond':'Major Depressive Disorder','query.term':'AREA[HasResults]true',
    'fields':'NCTId,DesignAllocation,InterventionType,ArmGroupType,OutcomeMeasureTitle,OutcomeMeasureReportingStatus,OutcomeMeasureType,OutcomeAnalysisPValue,OutcomeAnalysisPValueComment',
    'countTotal':'true','pageSize':1000})
frame={k:s for k,s in all_studies.items() if eligible(s)}
for pool in [all_studies,frame]:
    print(len(pool),sha256('\n'.join(sorted(pool)).encode()).hexdigest())
    for tag,pat in [('clinician global',CG),('Hamilton or MADRS',DEP),('patient global',PG)]:
        hits=[(k,o) for k,s in pool.items() for o in outcomes(s) if re.search(pat,o['title'],re.I)]
        posted=[(k,o) for k,o in hits if o.get('reportingStatus')=='POSTED']
        print(tag,len({k for k,o in hits}),len({k for k,o in posted}),
              len({k for k,o in posted if o['type']=='PRIMARY'}))
print('patient global IDs', sorted({k for k,o in hits}))
print('not posted',sum(o.get('reportingStatus')=='NOT_POSTED' for s in frame.values() for o in outcomes(s)))
flags=[]
for k,s in all_studies.items():
    tests=[a for o in outcomes(s) if o['type']=='PRIMARY' for a in o.get('analyses',[])
           if a.get('pValue','').replace(' ','') in ('<0.025','<.025','<0.05','<.05')]
    if len(tests)>=2:
        flags.append(k)
print('two or more threshold-shaped primary entries',sorted(flags))
studies=fetch({'query.id':','.join(sorted({k for k,o in hits}|{'NCT00452543'})),
               'fields':'NCTId,OutcomeMeasure','pageSize':100,'countTotal':'true'})
D={k[3:]:outcomes(s) for k,s in studies.items()}


def cells(o,i=0):
    return o['classes'][i]['categories'][0]['measurements']


def values(o,i=0):
    return [float(e['value']) for e in cells(o,i)]


def counts(o):
    return [int(e['value']) for e in o['denoms'][0]['counts']]


# Zero-based results table indices and class indices. Compare printed arm means.
for trial,j,c,h in [('00105989',5,0,9),('00406848',2,0,5),('00775203',0,2,7),
                    ('01000805',1,0,8),('01070329',1,0,12),('04423757',0,0,6)]:
    x,y=D[trial][j],D[trial][h]
    assert re.search(DEP,x['title'],re.I) and re.search(PG,y['title'],re.I)
    for o in (x,y):
        assert len(o['groups'])==2 and 'placebo' in o['groups'][1]['title'].lower()
    print(trial,x['title'][:48],values(x,c),values(y))

for j in [1,9]:
    o=D['00775203'][j]
    nums=values(o,-1)
    n=counts(o)
    print('trazodone',nums,n,round(100*(nums[0]/n[0]-nums[1]/n[1]),2))

v=D['00592384']
assert sum(o.get('reportingStatus')=='NOT_POSTED' for o in v)==12
assert v[11]['title']=='Patient Global Impression' and v[11]['reportingStatus']=='NOT_POSTED'
for o in (v[0],v[13]):
    assert o['analyses'][0]['pValue']=='<.025'
    print(o['title'],o['analyses'][0]['pValueComment'])

a=D['00452543'][1]
assert a['unitOfMeasure']=='Drinking days' and a['dispersionType']=='Standard Deviation'
assert counts(a)==[12,11] and values(a)==[61,61] and [e['spread'] for e in cells(a)]==['53','86']
for o in D['00452543'][1:4]:
    print(o['title'],o['analyses'][0]['pValue'],o['analyses'][0]['pValueComment'])
# Even allowing changes from -85 to +85 and rounding to nearest integer.
assert 11*(85**2-60.5**2)<10*85.5**2
print('minimum symmetric limit in whole days',next(b for b in range(61,200) if 11*(b*b-60.5**2)>=10*85.5**2))

ket=D['01627782']
assert ket[8]['dispersionType']=='Full Range'
assert [m['spread'] for m in cells(ket[8])]==[m['spread'] for m in cells(ket[1])]
assert [m['spread'] for m in cells(ket[7],-1)]==[m['spread'] for m in cells(ket[1],-1)]
print('ketamine full-range fields',[(m['lowerLimit'],m['upperLimit'],m['spread']) for m in cells(ket[8])])
assert stamp==get(API+'version')['dataTimestamp']

pmids='19552867 23724353 23138680 19724732 21838410 21838411 39715042 25607727'.split()
url='https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=SRC:MED%20AND%20('+'%20OR%20'.join('EXT_ID:'+i for i in pmids)+')&resultType=core&format=json'
abstracts={r['id']:' '.join(r['abstractText'].split()) for r in get(url)['resultList']['result']}
assert set(abstracts)==set(pmids)
assert 'P = .42' in abstracts['25607727'] and 'P = .02' in abstracts['25607727']
print('abstracts naming patient global or PGI',
      sorted(i for i,t in abstracts.items() if re.search(PG,t,re.I)))
def posted(s,pattern):
    return any(o.get('reportingStatus')=='POSTED' and re.search(pattern,o['title'],re.I) for o in outcomes(s))
subset=[s for s in frame.values() if posted(s,DEP)]
print('within scale screen',len(subset),sum(posted(s,CG) for s in subset),sum(posted(s,PG) for s in subset))

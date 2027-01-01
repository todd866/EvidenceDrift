"""ClinicalTrials.gov frozen search. Python 3.11+, optional cached response directory."""
from collections import Counter
from hashlib import sha256
import json, re, sys
from pathlib import Path
from urllib.request import urlopen
from math import erfc, sqrt, log

query='https://clinicaltrials.gov/api/v2/studies?query.cond=Major%20Depressive%20Disorder&query.intr=desvenlafaxine&filter.advanced=AREA%5BHasResults%5Dtrue&fields=NCTId,OrgStudyId,BriefTitle,HasResults,ParticipantFlowModule,OutcomeMeasuresModule,EnrollmentInfo&pageSize=100&countTotal=true'
def get(url,name):
    return json.loads((Path(sys.argv[1])/name).read_bytes() if sys.argv[1:] else urlopen(url,timeout=60).read())
def ident(d):
    return d['protocolSection']['identificationModule']['nctId']
page=get(query,'somdd2')
studies=sorted(page['studies'],key=ident)
assert len(studies)==page['totalCount']==len(set(map(ident,studies)))==36
digest=sha256(json.dumps(studies,sort_keys=True).encode()).hexdigest()
assert digest=='498360cfa9dec2a07777f92424a0f70fd33b8de9b035a9e52f4bf74eaec7355f',digest

def counts(t):
    ds=t.get('denoms',[])
    if len(ds)!=1 or ds[0]['units']!='Participants':return {}
    return {x['groupId']:int(x['value']) for x in ds[0]['counts']}
def possible(n,v):
    f=10**len(v.split('.')[1])
    return [k for k in range(n+1) if abs(200*f*k-2*n*int(v.replace('.','')))<=n]
def outcomes(d):
    return d['resultsSection'].get('outcomeMeasuresModule',{}).get('outcomeMeasures',[])
flags=[Counter() for _ in range(3)]
eligible=Counter()
tests=Counter()
alerts=[]
for d in studies:
    i=ident(d)
    for j,t in enumerate(outcomes(d),1):
        for b in t.get('analyses',[]):
            try:
                l,h,p,pct=[float(b[k]) for k in ['ciLowerLimit','ciUpperLimit','pValue','ciPctValue']]
                typ=b['paramType'].lower()
            except (KeyError,ValueError):continue
            if pct!=95 or not ('ratio' in typ or 'difference' in typ or typ=='lsmd'):continue
            null=int('ratio' in typ)
            if null in (l,h) or p==0.05:continue
            tests[i]+=1
            if (l<null<h)==(p<.05):alerts.append((i,j,l,h,p))
        if not t['title'].lower().startswith('percentage') or t.get('paramType')!='NUMBER':continue
        top=counts(t)
        if not top:continue
        for cl in t.get('classes',[]):
            mid=counts(cl) or top
            text=re.search(r'\(n\s*=\s*([0-9, ]+)\)',cl.get('title',''),re.I)
            local=mid
            if text:
                ns=[int(x) for x in text[1].split(',')]
                if len(ns)==len(mid) and not counts(cl):
                    local=dict(zip(mid,ns))
            for cat in cl.get('categories',[]):
                assert not cat.get('denoms')
                for x in cat.get('measurements',[]):
                    g,v=x['groupId'],x.get('value','')
                    if not re.fullmatch(r'[0-9]+[.][0-9]+',v) or not top.get(g):continue
                    eligible[i]+=1
                    for k,den in enumerate([top,mid,local]):
                        if not possible(den[g],v):flags[k][i]+=1
print('cells, records',sum(eligible.values()),len(eligible))
for f in flags:print(sum(f.values()),f)
print('CI checks, records, flags',sum(tests.values()),len(tests),alerts)
s,=[d for d in studies if ident(d)=='NCT00406640']
o=outcomes(s)
periods=s['resultsSection']['participantFlowModule']['periods']
assert 'Non-Responders' in periods[2]['title']
start=periods[2]['milestones'][0]
assert start['type']=='STARTED' and [int(x['numSubjects']) for x in start['achievements']]==[69,60]
assert 'entered into the open label extension phase' in o[10]['populationDescription']
assert counts(o[10])==counts(o[0])=={'OG000':185,'OG001':203}
assert counts(o[11])=={'OG000':64,'OG001':59}
for j in [0,1,2,3,4,5,6,7,8,10,11]:
    t=o[j]
    values=[x['value'] for x in t['classes'][0]['categories'][0]['measurements']]
    print(j+1,t['title'][:23],list(counts(t).values()),values,[x['pValue'] for x in t.get('analyses',[])])
    if j in [10,11]:
        print('at 64 and 59',[possible(n,v) for n,v in zip([64,59],values)])
a=o[1]['analyses'][0]
assert (a['paramValue'],a['ciLowerLimit'],a['ciUpperLimit'],a['pValue'])==('0.608','0.40','0.92','0.077')
se=log(.92/.40)/(2*1.959964)
print('conditional two-sided Wald p',erfc(abs(log(.608))/se/sqrt(2)))
abstract=get('https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:21323394%20AND%20SRC:MED&resultType=core&format=json','ol.json')['resultList']['result'][0]['abstractText']
assert sha256(abstract.encode()).hexdigest()=='c762241b1b57ec2024f1e1f41c9a3278cb3ecda8d4863c13e2ead65c6f5faf25'
assert '123 patients' in abstract and '56-58%' in abstract and 'NCT00406640' in abstract
assert [sum(f.values()) for f in flags]==[234,200,12]
assert flags[-1]=={'NCT00669110':10,'NCT00406640':2}
child,=[d for d in studies if ident(d)=='NCT00669110']
vals=[[],[]]
for j in [4,6]:
    t=outcomes(child)[j-1]
    assert list(counts(t).values())==[20,20]
    for cl in t['classes']:
        if cl['title'].split(':')[0]=='Outpatient Week 1':
            for k,x in enumerate(cl['categories'][0]['measurements']):
                assert x['groupId']==f'OG00{k}'
                vals[k].append(x['value'])
for vs,size in zip(vals,[15,19]):
    assert len(vs)==5 and [n for n in range(1,21) if all(possible(n,v) for v in vs)]==[size]
    assert sum(possible(size,v)[0] for v in vs[1:])==size
    print('compatible week 1',size,vs)

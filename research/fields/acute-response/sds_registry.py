"""Paired outcome-denominator screen. Supply a saved response or query live."""
from collections import Counter
from pathlib import Path
import sys, re, json
import requests
params={'query.cond':'"Major Depressive Disorder"','query.outc':'"Sheehan Disability Scale" AND (MADRS OR "Montgomery")','filter.advanced':'AREA[HasResults]true AND AREA[DesignAllocation]RANDOMIZED','fields':'NCTId,BriefTitle,LeadSponsorName,OutcomeMeasuresModule','pageSize':100,'countTotal':'true'}
url='https://clinicaltrials.gov/api/v2/studies'

if len(sys.argv)>1:
    result=json.loads(Path(sys.argv[1]).read_bytes())
else:
    res=requests.get(url,params=params,timeout=90)
    res.raise_for_status()
    result=res.json()
assert len(result['studies'])==result['totalCount'] and 'nextPageToken' not in result
reasons=Counter()
def first(items,pattern):
    return next((x for x in items if re.search(pattern,x['title'],re.I)),None)
def counts(x):
    d,=x['denoms']
    assert d['units']=='Participants'
    byid={g['groupId']:int(g['value']) for g in d['counts']}
    return {g['title']:byid[g['id']] for g in x['groups']}
print('nct\tsponsor\tvortioxetine_arm\twork_rule\tmadrs\tsds\tminimum_outside\tby_arm_madrs_sds')
for t in sorted(result['studies'],key=lambda t:t['protocolSection']['identificationModule']['nctId']):
    p=t['protocolSection']
    os=t['resultsSection']['outcomeMeasuresModule']['outcomeMeasures']
    m=first(os,r'montgomery|madrs')
    s=first(os,r'sheehan disability|\bSDS\b')
    if not s or not m: reasons['title']+=1;continue
    if m['type']!='PRIMARY': reasons['primary']+=1;continue
    if s['timeFrame']!=m['timeFrame']:reasons['time']+=1;continue
    a,b=counts(m),counts(s)
    assert a.keys()==b.keys() and len(a)==len(m['groups'])==len(s['groups'])
    assert sum(a.values()) and sum(b.values())
    info=(s.get('populationDescription','')+' '+s.get('description','')).lower()
    rule='unclassified'
    if 'unrelated to the disorder' in info:
        if 'exception of the work/school' in info:rule='exception'
        elif 'set to missing' in info:rule='total_missing'
        else:rule='inspect'
    print(p['identificationModule']['nctId'],p['sponsorCollaboratorsModule']['leadSponsor']['name'],
          int(any('vortioxetine' in g.lower() for g in a)),rule,sum(a.values()),sum(b.values()),
          sum(max(0,a[g]-b[g]) for g in a),','.join(f'{a[g]}/{b[g]}' for g in a),sep='\t')
print(result['totalCount'],reasons,file=sys.stderr)

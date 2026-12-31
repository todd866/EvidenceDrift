"""Compare two channels of depression trial visibility, without treating either as exhaustive."""
import sys,json,hashlib,time,urllib.request,collections
from pathlib import Path
import openpyxl
root=Path(sys.argv[1])
path=root/'reg.xlsx'
assert hashlib.sha256(path.read_bytes()).hexdigest()=='3181392f8fcab7f09a05c33022e2d8a1f28f1793cbca43940146cd2d193a8cfc'
w=openpyxl.load_workbook(path,read_only=True)
def rows(sheet):
    t=w[sheet]
    t.reset_dimensions()
    it=t.values
    h=next(it)
    for r in it:
        yield dict(zip(h,r))
trials={r['Trial ID']:r for r in rows('trials_detailed')}
pub={r['trial_id'] for r in rows('publications') if r.get('pmid')}
ids=sorted(i for i,t in trials.items() if i.startswith('NCT') and t['Status']=='Completed'
           and t.get('Completion date') and 2010<=t['Completion date'].year<=2020)
print(len(trials),len(pub),len(ids),flush=True)
fields='NCTId,HasResults,ResultsFirstPostDate,DesignAllocation,PrimaryCompletionDate,StudyType,OverallStatus,LeadSponsorClass,EnrollmentCount,EnrollmentType,Phase'
studies={}
for j in range(0,len(ids),80):
    block=ids[j:j+80]
    url='https://clinicaltrials.gov/api/v2/studies?pageSize=100&filter.ids='+','.join(block)+'&fields='+fields
    cache=root/(hashlib.sha256(url.encode()).hexdigest()+'.json')
    if not cache.exists() and '--collect' in sys.argv:
        with urllib.request.urlopen(url,timeout=40) as response:
            data=json.load(response)
        cache.write_text(json.dumps(data,sort_keys=True))
        time.sleep(.6)
    for study in json.loads(cache.read_text())['studies']:
        i=study['protocolSection']['identificationModule']['nctId']
        assert i in block and i not in studies
        studies[i]=study
print('missing',set(ids)-studies.keys())
assert len(trials)==8853 and len(pub)==3094 and len(studies)==len(ids)==2557
print('snapshot',hashlib.sha256(json.dumps(studies,sort_keys=True).encode()).hexdigest())
records=[]
for i,s in studies.items():
    p=s['protocolSection']
    d=p['designModule']
    st=p['statusModule']
    if (st['overallStatus']!='COMPLETED' or d.get('studyType')!='INTERVENTIONAL'
            or d.get('designInfo',{}).get('allocation')!='RANDOMIZED'):
        continue
    when=st.get('resultsFirstPostDateStruct',{}).get('date')
    assert bool(when)==s['hasResults']
    t=trials[i]
    records.append((t.get('sponsor_type'),t['Includes drug intervention'],t['Completion date'].year,
                    i in pub,bool(when and int(when[:4])<=2023),bool(when)))
def describe(sub):
    return [sum((a,b)==pair for *_,a,b,_ in sub)
            for pair in [(True,True),(True,False),(False,True),(False,False)]]
print('both, link only, post only, neither',describe(records))
print('later postings among neither',sum(late and not a and not b for *_,a,b,late in records))
for k in sorted(set((r[0] or 'NA',r[1]) for r in records)):
    print(k,describe([r for r in records if (r[0] or 'NA',r[1])==k]))

# Direct standardization to industry trials on shared support.
from fractions import Fraction as F
for phase in (False,True):
    strata=collections.defaultdict(lambda:[[],[]])
    for i,s in studies.items():
        p=s['protocolSection']
        d=p['designModule']
        st=p['statusModule']
        t=trials[i]
        names=('Academic & public sector','Healthcare industry')
        e=d.get('enrollmentInfo',{})
        if (st['overallStatus']!='COMPLETED' or d.get('studyType')!='INTERVENTIONAL'
                or d.get('designInfo',{}).get('allocation')!='RANDOMIZED'
                or t['Includes drug intervention']!='Yes' or t.get('sponsor_type') not in names
                or e.get('type')!='ACTUAL' or not e.get('count')):
            continue
        when=st.get('resultsFirstPostDateStruct',{}).get('date')
        key=(t['Completion date'].year,sum(e['count']>=j for j in [50,100,250,500]),
             tuple(d.get('phases',[])) if phase else ())
        a,b=i in pub,bool(when and int(when[:4])<=2023)
        strata[key][names.index(t['sponsor_type'])].append((a,b,a or b))
    shared=[v for v in strata.values() if all(v)]
    n=sum(len(v[1]) for v in shared)
    print('phase',phase,'academic and industry on shared support',sum(len(v[0]) for v in shared),n)
    for j in (0,1):
        print('link, post, either',*[round(float(sum(len(v[1])*F(sum(x[k] for x in v[j]),len(v[j])) for v in shared)/n),4) for k in range(3)])

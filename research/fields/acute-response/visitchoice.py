"""One observed visit per person and matched depression remission definitions."""
from collections import Counter
from pathlib import Path
from statistics import mean
import sys, json, re
from urllib.parse import urlencode
from urllib.request import urlopen


def outcomes():
    args={'query.cond':'"Major Depressive Disorder"',
          'filter.advanced':'AREA[HasResults]true AND AREA[DesignAllocation]RANDOMIZED AND AREA[InterventionType]DRUG AND AREA[Phase](PHASE2 OR PHASE3) AND AREA[OverallStatus]COMPLETED AND AREA[PrimaryOutcomeMeasure](MADRS OR Montgomery)',
          'fields':'NCTId,BriefTitle,LeadSponsorClass,StartDate,CompletionDate,ResultsFirstPostDate,PrimaryOutcome,SecondaryOutcome,OtherOutcome,OutcomeMeasuresModule',
          'pageSize':50,'countTotal':'true'}
    studies=[]
    while True:
        with urlopen('https://clinicaltrials.gov/api/v2/studies?'+urlencode(args),timeout=90) as r:
            j=json.load(r)
        if not studies: total=j['totalCount']
        studies.extend(j['studies'])
        if 'nextPageToken' not in j:break
        args['pageToken']=j['nextPageToken']
    assert len(studies)==total
    return studies


def arms(e):
    counts={d['groupId']:int(d['value']) for d in e['denoms'][0]['counts']}
    rates={d['groupId']:float(d['value']) for d in e['classes'][0]['categories'][0]['measurements']}
    assert len(e['classes'])==1 and 'percentage' in e['unitOfMeasure'].lower()
    result={}
    for g in e['groups']:
        k=g['id']
        n=counts[k]
        hits,=[i for i in range(n+1) if abs(100*i/n-rates[k])<.050001]
        result[g['title']]=(n,hits)
    return result


def screen(studies):
    ids=set()
    terms=r'sustain|consecut|durable|persistent|maintain|any visit|at least once|time to (first )?(response|remission)|relapse|stable (response|remission)|best (response|change)'
    selected=[]
    totals={'TC':Counter(),'placebo':Counter()}
    for s in studies:
        key=s['protocolSection']['identificationModule']['nctId']
        assert key not in ids
        ids.add(key)
        items=s['resultsSection']['outcomeMeasuresModule']['outcomeMeasures']
        assert any(e['type']=='PRIMARY' and re.search('MADRS|montgomery',e['title'],re.I) for e in items)
        texts=[e['title']+' '+e.get('description','') for e in items]
        if any(re.search(terms,t,re.I) and re.search('madrs|montgomery',t,re.I) for t in texts):
            selected.append(key)
        if key not in {'NCT01157078','NCT01197508','NCT01180400','NCT01153347'}:continue
        end,=[e for e in items if e['title'].startswith('Remission in Depressive Symptoms')]
        sustained,=[e for e in items if e['title'].startswith('Sustained Remission')]
        assert all('≤8' in e['title'] and 'Week 16' in e['title'] for e in [end,sustained])
        assert 'Week 12, Week 14' in sustained['title']
        a,b=arms(end),arms(sustained)
        assert a.keys()==b.keys()
        with urlopen('https://clinicaltrials.gov/api/v2/studies/'+key,timeout=45) as r:
            flow=json.load(r)['resultsSection']['participantFlowModule']
        period,=flow['periods']
        start=period['milestones'][0]
        assert start['type']=='STARTED'
        ids_by_group={g['id']:g['title'] for g in flow['groups']}
        sizes={ids_by_group[x['groupId']]:int(x['numSubjects']) for x in start['achievements']}
        assert sizes.keys()==a.keys()
        for name,(n,k) in a.items():
            m,h=b[name]
            N=sizes[name]
            assert n<=N and m<=N
            minimum=max(0,k-h-(N-m))
            print(key,name,N,n,k,m,h,minimum)
            assert m<=n and k/n>h/m
            totals['placebo' if name=='Placebo' else 'TC'].update(N=N,n=n,k=k,m=m,h=h,minimum=minimum)
        if key=='NCT01197508':
            for e in [end,sustained]:
                target={g['id'] for g in e['groups'] if g['title'] in ('Placebo','4 mg BID TC-5214')}
                comp,=[v for v in e['analyses'] if set(v['groupIds'])==target]
                print('4 mg vs placebo OR, CI, p',*[comp[k] for k in ('paramValue','ciLowerLimit','ciUpperLimit','pValue')])
    print(len(ids),len(selected),sorted(selected))
    print(totals)
    assert sum(v['n'] for v in totals.values())==1909


def oncology():
    from tbcrc import changes
    sums=Counter({0:1})
    for person in changes:
        nxt=Counter()
        for total,n in sums.items():
            for x in person:nxt[total+x]+=n
        sums=nxt
    print('combinations, maximum sum, multiplicity',sum(sums.values()),max(sums),sums[max(sums)])
    for target in (1,10):
        print('threshold, ever, expected if uniform, always',target,
              sum(max(p)>=target for p in changes),
              sum(mean(x>=target for x in p) for p in changes),
              sum(min(p)>=target for p in changes))


if __name__=='__main__':
    screen(json.loads(Path(sys.argv[1]).read_text()) if len(sys.argv)>1 else outcomes())
    oncology()

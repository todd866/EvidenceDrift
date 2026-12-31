"""Separate registry visibility from the outcome mix of visible trials."""
from collections import defaultdict
import csv
from fractions import Fraction as F
import hashlib
import json
from pathlib import Path
import re
import sys
from birth_registry import tag,posted

SHA='2bf01a018d251cbabd4496d095f66066e7734bb8cde2b24228ee19c450243e88'
KEYS=('site','drug','era')
OUT=('results','registered_L','numeric_L','numeric_C','both')


def before(submitted,start):
    if not all(re.match(r'^\d{4}-\d{2}',v) for v in (submitted,start)):
        return 'unknown'
    return 'early' if submitted[:7]<start[:7] else 'same_or_later'


def flags(titles):
    return {tag(s) for s in titles}-{''}


def extract(key,v):
    p=v['protocolSection']
    if p['identificationModule']['nctId']!=key:
        raise ValueError('identity')
    status=p['statusModule']
    year=int(status['completionDateStruct']['date'][:4])
    if not 2010<=year<=2022:
        raise ValueError('completion year')
    classes=p['sponsorCollaboratorsModule']['leadSponsor']['class']
    if classes not in ('INDUSTRY','OTHER','NETWORK','OTHER_GOV'):
        raise ValueError(classes)
    sites={x.get('country') for x in p.get('contactsLocationsModule',{}).get('locations',[])}-{None}
    types={x.get('type') for x in p.get('armsInterventionsModule',{}).get('interventions',[])}-{None}
    outcomes=p.get('outcomesModule',{})
    titles=[x['measure'] for k in ('primaryOutcomes','secondaryOutcomes') for x in outcomes.get(k,[])]
    results=v.get('resultsSection',{}).get('outcomeMeasuresModule',{}).get('outcomeMeasures',[])
    numeric=[x['title'] for x in results if posted(x)]
    reg=flags(titles)
    hit=flags(numeric)
    if hit and not v['hasResults']:
        raise ValueError('results incoherent')
    return dict(nct=key,sponsor=classes,industry=int(classes=='INDUSTRY'),
        site='US' if 'United States' in sites else ('other' if sites else 'unknown'),
        drug='drug' if 'DRUG' in types else ('other' if types else 'unknown'),
        era='early' if year<=2015 else 'late',
        submit=before(status.get('studyFirstSubmitDate',''),status.get('startDateStruct',{}).get('date','')),
        results=int(v['hasResults']),registered_L=int('L' in reg),registered_C=int('C' in reg),
        numeric_L=int('L' in hit),numeric_C=int('C' in hit),both=int(hit=={'L','C'}),
        independent_L=int(any(re.search(r'\blive[ -]?(birth|born)',s,re.I) for s in numeric)),
        independent_C=int(any(re.search(r'\bclinical pregnan',s,re.I) for s in numeric)))


def standardized(rows,keys):
    groups=defaultdict(lambda:[[],[]])
    for r in rows:
        groups[tuple(r[k] for k in keys)][int(r['industry'])].append(r)
    keep=[g for g in groups.values() if all(g)]
    counts=[sum(len(g[i]) for g in keep) for i in (0,1)]
    if not keep:
        return counts,{}
    return counts,{k:[sum(F(sum(r[k] for r in g[i]),len(g[i]))*sum(map(len,g))
                          for g in keep)/sum(counts) for i in (0,1)] for k in OUT}


def summarize(rows):
    for name,sub in [('all',rows),('early_submit',[r for r in rows if r['submit']=='early']),
                     ('known',[r for r in rows if 'unknown' not in [r[k] for k in KEYS]])]:
        print(name)
        for i in (0,1):
            group=[r for r in sub if r['industry']==i]
            print(i,len(group),*[sum(r[k] for r in group) for k in OUT],
                  *[(sum(r['numeric_'+x] for r in group if r['registered_'+x]),
                     sum(r['registered_'+x] for r in group)) for x in 'LC'])
        for keys in [(),*[(k,) for k in KEYS],KEYS]:
            counts,stats=standardized(sub,keys)
            print('+'.join(keys) or 'raw',counts,[[round(float(100*x),3) for x in pair] for pair in stats.values()])
    print('other_title_matches',[r['nct'] for r in rows if any(r['independent_'+x]!=r['numeric_'+x] for x in 'LC')])


if __name__=='__main__':
    path=Path(sys.argv[1])
    if path.suffix=='.csv':
        with path.open() as f:
            rows=[{k:int(v) if v in ('1','0') else v for k,v in r.items()} for r in csv.DictReader(f)]
        summarize(rows)
    else:
        raw=path.read_bytes()
        if hashlib.sha256(raw).hexdigest()!=SHA:
            raise ValueError('snapshot changed')
        rows=[extract(k,v) for k,v in json.loads(raw).items()]
        out=csv.DictWriter(sys.stdout,fieldnames=list(rows[0]),lineterminator='\n')
        out.writeheader()
        out.writerows(rows)

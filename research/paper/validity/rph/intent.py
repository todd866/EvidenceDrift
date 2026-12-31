"""Sponsor comparison in current ClinicalTrials.gov protocol titles."""
import csv,hashlib,json,re,sys
from collections import Counter,defaultdict
from fractions import Fraction as F
from math import comb
from pathlib import Path

HASH='718032aff83d0b49ca366401b79ab155cbba84db5351bbf289f9234bb5af6b8e'


def tags(t):
    s=t.lower()
    if re.search('miscarriage|preterm delivery|pregnancy loss',s) and not (
        'clinical pregnancy and miscarriage' in s or 'clinical pregnancy, ongoing pregnancy' in s):
        return set()
    return {k for k,p in [('C',r'\bclinical pregnan'),('L',r'\blive[ -]?(?:birth|born)')]
            if re.search(p,s)}


def extract(raw,old):
    if hashlib.sha256(raw).hexdigest()!=HASH:
        raise ValueError('reassess updated cohort')
    for key,r in json.loads(raw).items():
        p=r['protocolSection']
        om=p.get('outcomesModule',{})
        def labels(part):
            return set().union(*(tags(x['measure']) for x in om.get(part+'Outcomes',[])))
        primary=labels('primary')
        alltags=primary|labels('secondary')
        titles=' '.join(x['measure'] for x in om.get('primaryOutcomes',[])).lower()
        anytitles=' '.join(x['measure'] for g in om.values() for x in g).lower()
        sm=p['statusModule']
        start=sm.get('startDateStruct',{}).get('date','')
        types={i['type'] for i in p.get('armsInterventionsModule',{}).get('interventions',[])}
        yield dict(study=key,industry=int(p['sponsorCollaboratorsModule']['leadSponsor']['class']=='INDUSTRY'),
            drug=int(bool(types&{'DRUG','BIOLOGICAL'})),year=int(sm['completionDateStruct']['date'][:4]),
            birthproxy=int(bool(re.search(r'ongoing pregnan|vital pregnan|delivery|good birth|live[ -]?(?:birth|born)',titles))),
            reproductive=int(bool(re.search(r'pregnan|live[ -]?(birth|born)|oocyte|ovulat|embryo|implantation|fertiliz|fertilis',anytitles))),
            n=p['designModule'].get('enrollmentInfo',{}).get('count',-1),
            early=int(len(start)>=7 and sm['studyFirstSubmitDate'][:7]<start[:7]),
            posted=int(r['hasResults']),old=int(key in old),c=int('C' in alltags),
            l=int('L' in alltags),primary=int('L' in primary))


def stratum(r):
    return (r['drug'],(r['year']-2008)//5,
            -1 if r['n']<0 else int(r['n']>=100)+int(r['n']>=300))


def groups(rows,y):
    return tuple((sum(r[y] for r in rows if r['industry']==g),
                  sum(r['industry']==g for r in rows)) for g in (1,0))


def exact(blocks):
    # Each block contains ((industry events, total),(other events, total)).
    dist=Counter({0:1})
    expect=F(0)
    observed=0
    for (a,n),(b,m) in blocks:
        if not (0<=a<=n and 0<=b<=m and n*m>0):
            raise ValueError('invalid stratum')
        k=a+b
        observed+=a
        expect+=F(n*k,n+m)
        tmp=Counter()
        for j in range(max(0,k-m),min(n,k)+1):
            ways=comb(n,j)*comb(m,k-j)
            for i,v in dist.items():
                tmp[i+j]+=ways*v
        dist=tmp
    return F(sum(v for i,v in dist.items() if abs(i-expect)>=abs(observed-expect)),sum(dist.values()))


def describe(rows,y='l'):
    bins=defaultdict(list)
    for r in rows:
        bins[stratum(r)].append(r)
    blocks=[groups(v,y) for v in bins.values() if len({r['industry'] for r in v})==2]
    n1=sum(v[0][1] for v in blocks)
    n0=sum(v[1][1] for v in blocks)
    if n1+n0==0:
        return groups(rows,y),None
    est=sum((n+m)*(F(a,n)-F(b,m)) for (a,n),(b,m) in blocks)/(n1+n0)
    return groups(rows,y),(len(blocks),n1,n0,round(float(est)*100,2),round(float(exact(blocks)),5))


def report(rows):
    print('frames',Counter((r['posted'],r['old']) for r in rows))
    for k,sel in [('new',lambda r:not r['old']),('all',lambda r:True),
                  ('posted',lambda r:r['posted']),('unposted',lambda r:not r['posted']),
                  ('early',lambda r:r['early']),('early new',lambda r:r['early'] and not r['old'])]:
        frame=[r for r in rows if sel(r)]
        subset=[r for r in frame if r['c']]
        print(k,len(frame),describe(subset),groups(subset,'primary'))
    print('all primary live',describe(rows,'primary'))
    print('all live',describe(rows))
    for key in ('early','reproductive','drug','posted','new','all'):
        frame=[r for r in rows if (not r['old'] if key=='new' else r.get(key,1))]
        print(key,'primary',describe(frame,'primary'),'proxy',groups(frame,'birthproxy'))
    print('new by drug',[(d,groups([r for r in rows if r['c'] and not r['old'] and r['drug']==d],'l')) for d in (0,1)])


if __name__=='__main__':
    with open('birth_registry_extract.csv') as f:
        old={r['study'] for r in csv.DictReader(f)}
    rows=list(extract(Path(sys.argv[1]).read_bytes(),old))
    with open(sys.argv[2],'w') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n')
        w.writeheader()
        w.writerows(rows)
    report(rows)

"""Composition of retrieved evidence. Run with census for the population part alone."""
from collections import Counter, defaultdict
from bisect import bisect_right
from math import sqrt
import sys
from domains import DOMAINS, headings
from visibility import compare
from posted_fetch import source, key, read, Path
from posted import inspect
from endpoint_summary import evidence

def fields(x):
    p=x['protocolSection']
    d=p['designModule']
    info=d['designInfo']
    s=p['statusModule']
    e=d.get('enrollmentInfo',{})
    n=e.get('count',0) if e.get('type')=='ACTUAL' else 0
    cell=(s['primaryCompletionDateStruct']['date'][:4], '+'.join(d.get('phases',[])) or 'UNKNOWN',
          bisect_right([1,50,100,250,500],n),
          compare(s.get('studyFirstSubmitDate'),s.get('startDateStruct',{}).get('date')),
          info.get('interventionModel','?'), info.get('maskingInfo',{}).get('masking','?'))
    return p['sponsorCollaboratorsModule']['leadSponsor']['class'],int(x['hasResults']),cell

def standard(rows,depth,minimum):
    cells=defaultdict(lambda:[[],[]])
    for sponsor,posted,cell in rows:
        cells[cell[:depth]][int(sponsor!='INDUSTRY')].append(posted)
    keep=[v for v in cells.values() if min(map(len,v))>=minimum]
    n=[sum(len(v[i]) for v in keep) for i in range(2)]
    if not keep:return None
    crude=[sum(sum(v[i]) for v in keep)/n[i] for i in range(2)]
    adj=[sum(sum(map(len,v))*sum(v[i])/len(v[i]) for v in keep)/sum(n) for i in range(2)]
    return len(keep),*n, *[round(x*100,3) for r in (crude,adj) for x in (*r,r[0]-r[1])]

def census(data):
    print('reference depth minimum cells industry_n ref_n crude_I crude_ref gap pooled_I pooled_ref gap (%)')
    for label in ('nonindustry','OTHER'):
        rows=[v for v in data.values() if label=='nonindustry' or v[0] in ('INDUSTRY','OTHER')]
        for d,m in [(0,1),(2,1),(3,1),(4,1),(6,1),(6,5)]:
            print(label,d,m,*standard(rows,d,m))
    print('phase industry_n posted ref_n posted')
    for phase in sorted({v[2][1] for v in data.values()}):
        a=[[b for s,b,c in data.values() if (s=='INDUSTRY')==g and c[1]==phase] for g in (True,False)]
        print(phase,*[i for z in a for i in (len(z),sum(z))])

def share(annual,N,industry,group):
    def total(ids):
        return sum(N[y]*len(ids.intersection(v))/len(v) for y,v in annual.items())
    den=total(group)
    if not den:raise ValueError('empty retrieval route')
    r=total(industry & group)/den
    return r,{k:(int(k in industry)-r)*int(k in group)/den for v in annual.values() for k in v}

def interval(annual,N,a,b=None):
    r,t=a
    if b:
        r-=b[0]
        t={k:x-b[1][k] for k,x in t.items()}
    var=0
    for y,v in annual.items():
        n=len(v)
        mean=sum(t[k] for k in v)/n
        var+=N[y]**2*(1-n/N[y])*sum((t[k]-mean)**2 for k in v)/(n*(n-1))
    h=1.96*sqrt(var)
    return [round(100*z,3) for z in (r,r-h,r+h)]

def sample(annual,data):
    ids=set(sum(annual.values(),[]))
    N=Counter(v[2][0] for v in data.values())
    assert all(data[k][2][0]==y for y,v in annual.items() for k in v)
    industry={k for k,v in data.items() if v[0]=='INDUSTRY'}
    truth=(len(industry)/len(data),dict.fromkeys(ids,0))
    A={key(x) for f in Path('posted').glob('*.json') for x in read(f)['studies'] if inspect(x)[0]['interval']}
    links,papers=read('literal.json'),read('papers.json')
    assert len(A)==77 and A<=ids and len(links)==268 and set(links)<=ids
    if not Path('endpoint.txt').exists():raise SystemExit('Require full endpoint aggregation first')
    results={(k,p):evidence(read(Path('endpoint',k+'-'+p)),papers[p]['abstract']) for k in links for p in links[k]}
    assert len(results)==382
    labels={key(x):headings(x)&set(DOMAINS) for f in Path('domains').glob('*.json') for x in read(f)['studies']}
    assert set(labels)==ids
    print('route n industry share and difference from known share, 95% limits (%)')
    for rule in ('restricted','exact','link'):
        B={k for (k,p),(c,_,q) in results.items() if rule=='link' or (c=='exact' and (q or rule=='exact'))}
        print(rule)
        rates={}
        for name,g in [('all',ids),('A',A),('B',B),('both',A&B),('either',A|B),('Aonly',A-B),('Bonly',B-A),('neither',ids-(A|B))]:
            r=rates[name]=share(annual,N,industry,g)
            print(name,len(g),len(g&industry),interval(annual,N,r),interval(annual,N,r,truth))
        for name in ('A','B'):
            print('either minus',name,interval(annual,N,rates['either'],rates[name]))
        print('heading n A B both either industry_in_either')
        for d in [*DOMAINS,'rest']:
            g={k for k,v in labels.items() if d in v or (d=='rest' and not v)}
            print(d,len(g),len(g&A),len(g&B),len(g&A&B),len(g&(A|B)),len(g&(A|B)&industry))

if __name__=='__main__':
    annual,items,_=source()
    data={key(x):fields(x) for x in sorted(items,key=key)
          if x['protocolSection']['designModule']['designInfo'].get('primaryPurpose')=='TREATMENT'}
    assert len(data)==29005 and sum(b for s,b,c in data.values())==7834
    assert sum(s=='INDUSTRY' for s,b,c in data.values())==7851
    if sys.argv[1:]==['census']:census(data)
    else:sample(annual,data)

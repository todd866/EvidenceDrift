"""Compare nested search rules. Disease headings may overlap."""
from posted_fetch import read,Path,key,source,hashlib
from collections import Counter,defaultdict
from math import sqrt

DOMAINS=['Cardiovascular Diseases','Neoplasms','Nervous System Diseases',
         'Mental Disorders','Digestive System Diseases','Respiratory Tract Diseases']

def headings(x):
    m=x.get('derivedSection',{}).get('conditionBrowseModule',{})
    return {a['term'] for k in ('meshes','ancestors') for a in m.get(k,[])}

def classify(papers):
    hits=defaultdict(lambda:[set(),set(),set()])
    for p,a in papers.items():
        for k in set().union(*a['links'].values()):
            hits[k][0].add(p)
            if k in a['links']['abstract']:
                hits[k][1].add(p)
                if 'Randomized Controlled Trial' in a['tags']:
                    hits[k][2].add(p)
    return hits

def ratio(annual,N,domain,success):
    # Taylor variance of an estimated domain mean. Include nonmembers as zeros.
    den=sum(N[y]*len(domain.intersection(ids))/len(ids) for y,ids in annual.items())
    if not den: return 'empty'
    r=sum(N[y]*len(domain.intersection(ids,success))/len(ids) for y,ids in annual.items())/den
    var=0
    for y,ids in annual.items():
        n=len(ids)
        v=[int(k in domain)*(int(k in success)-r) for k in ids]
        avg=sum(v)/n
        var+=N[y]**2*(1-n/N[y])*sum((a-avg)**2 for a in v)/(n*(n-1))
    h=1.96*sqrt(var)/den
    return '/'.join(f'{100*x:.1f}' for x in (r,r-h,r+h))

def run():
    annual,items,posted=source()
    ids=set(sum(annual.values(),[]))
    N=Counter(x['protocolSection']['statusModule']['primaryCompletionDateStruct']['date'][:4]
              for x in items if x['protocolSection']['designModule']['designInfo'].get('primaryPurpose')=='TREATMENT')
    assert sum(N.values())==29005
    data=[x for f in sorted(Path('domains').glob('*.json')) for x in read(f)['studies']]
    assert sorted(map(key,data))==sorted(ids)
    labels={key(x):headings(x) for x in data}
    groups={k:v.intersection(DOMAINS) for k,v in labels.items()}
    print('no headings',sum(not v for v in labels.values()),'number of domains',sorted(Counter(map(len,groups.values())).items()))
    papers=read('reverse.json')
    hits=classify(papers)
    broad,abstract,strict=[{k for k in ids if hits[k][i]} for i in range(3)]
    assert strict<=abstract<=broad and len(strict)==277
    losses=[broad-abstract,abstract-strict]
    print('n any abstract strict location_loss type_loss no_posting any_absent_posting strict_absent_posting')
    print('weighted % estimate/low/high for any, strict, loss')
    picks=[]
    for title in ['all',*DOMAINS,'unassigned']:
        d={k for k in ids if title=='all' or title in groups[k] or (title=='unassigned' and not groups[k])}
        if title in DOMAINS:
            for i,pool in enumerate(losses):
                if d&pool:
                    k=min(d&pool,key=lambda k:hashlib.sha256(('domain-loss-v1/'+k).encode()).digest())
                    picks.append((title,i,k,min(hits[k][i],key=int)))
        for mode in ('inclusive','exclusive'):
            if mode=='exclusive':
                if title not in DOMAINS:continue
                d={k for k in d if len(groups[k])==1}
            unposted=d-set(posted)
            print(title,mode,len(d),*[len(d&s) for s in [broad,abstract,strict,*losses,unposted,unposted&broad,unposted&strict]],
                  *[ratio(annual,N,d,s) for s in (broad,strict,broad-strict)])
    for t,i,k,p in picks:print('review',t,i,k,p)

if __name__=='__main__':run()

"""Aggregate the forward screen only on a complete, validated queue."""
from collections import Counter
from pathlib import Path
import hashlib,json,re
from posted_fetch import source,read,key
from posted import inspect
from detection import estimate

def evidence(answer,abstract):
    category=answer['category']
    assert category in ('exact','partial','different','unclear')
    q=answer.get('quote') or ''
    assert isinstance(q,str)
    literal=bool(q.strip()) and q in abstract
    assert answer['quote_found']==(bool(q) and q in abstract)
    return category,literal,literal and len(q.split())<=40 and any(c.isdigit() for c in q)

def tokens(s):
    return {t for t in re.findall(r'[^\W_]+',s.casefold()) if len(t)>1 or t.isdigit()}

def lexical(measure,ids,papers):
    q=tokens(measure)
    def rank(p):
        words=tokens(papers[p]['title']+' '+papers[p]['abstract'])
        return -len(q & words),int(p)
    return min(ids,key=rank)

def summarize(results,choice):
    exact={p for p,(c,l,r) in results.items() if c=='exact'}
    restricted={p for p in exact if results[p][2]}
    partial={p for p,(c,l,r) in results.items() if c=='partial'}
    return dict(exact=bool(exact),restricted=bool(restricted),loose=bool(exact|partial),
                random=len(exact)/len(results),lexical=choice in exact,
                review=[restricted,partial if not exact else set(),exact if choice not in exact else set()])

def check():
    annual,items,posted=source()
    N=Counter(x['protocolSection']['statusModule']['primaryCompletionDateStruct']['date'][:4]
              for x in items if x['protocolSection']['designModule']['designInfo'].get('primaryPurpose')=='TREATMENT')
    assert sum(N.values())==29005
    intervals={key(x) for f in Path('posted').glob('*.json') for x in read(f)['studies'] if inspect(x)[0]['interval']}
    assert len(intervals)==77 and intervals<=set(posted)
    records={key(x):x['protocolSection'] for f in Path('linked').glob('*.json') for x in read(f)['studies']}
    links,papers=read('literal.json'),read('papers.json')
    assert set(records)==set(sum(annual.values(),[])) and set(links)<=set(records)
    assert len(links)==268 and len(set(sum(links.values(),[])))==sum(map(len,links.values()))==382
    missing=[(k,p) for k,ids in links.items() for p in ids if not Path('endpoint',k+'-'+p).exists()]
    if missing:raise SystemExit(f'{len(missing)} missing pairs. No estimates.')
    counts=Counter()
    d={}
    for k,ids in sorted(links.items()):
        primary=records[k]['outcomesModule']['primaryOutcomes']
        choice=lexical(primary[0]['measure'],ids,papers)
        pairs={}
        for p in ids:
            abstract=papers[p]['abstract']
            assert k in abstract.upper() and 'Randomized Controlled Trial' in papers[p]['tags']
            t=evidence(read(Path('endpoint',k+'-'+p)),abstract)
            pairs[p]=t
            counts[t]+=1
        d[k]=dict(**summarize(pairs,choice),choice=choice,multi=len(ids)>1,many=len(primary)>1)
    print('article category literal restricted n')
    for t,n in sorted(counts.items()): print(*t,n)
    print('group n exact restricted exact_or_partial')
    for label,ids in [('all',set(d)),('posted',set(posted)),('not-posted',set(d)-set(posted)),
                      ('interval',intervals),('no-interval',set(d)-intervals),
                      ('single-primary',{k for k in d if not d[k]['many']}),('multiple-primary',{k for k in d if d[k]['many']}),
                      ('one-paper',{k for k in d if not d[k]['multi']}),('many-papers',{k for k in d if d[k]['multi']})]:
        group=[d[k] for k in sorted(ids&set(d))]
        print(label,len(group),*[sum(r[t] for r in group) for t in ('exact','restricted','loose')])
    for t in ('exact','restricted','loose','restricted_or_interval'):
        strata={y:[int((k in intervals or d.get(k,{}).get('restricted',False)) if t=='restricted_or_interval'
                      else d.get(k,{}).get(t,False)) for k in ids] for y,ids in annual.items()}
        print(t,sum(map(sum,strata.values())),estimate(strata,N))
    import numpy as np
    matrix=np.array([[r[t] for t in ('random','lexical','exact')] for r in d.values() if r['multi']],float)
    assert matrix.shape==(56,3)
    boot=np.random.default_rng(261227).integers(56,size=(20000,56))
    print('expected-one lexical all',matrix.sum(axis=0))
    for a,b in [(1,0),(2,0),(2,1)]:
        diff=matrix[:,a]-matrix[:,b]
        print(a,b,diff.mean(),np.quantile(diff[boot].mean(axis=1),[.025,.975]))
    order=sorted(d,key=lambda k:hashlib.sha256(('endpoint-review-v1/'+k).encode()).digest())
    for i in range(3):
        ids=[k for k in order if d[k]['review'][i]]
        print('review pool',i,len(ids))
        for k in ids[:4]:
            print('review',i,k,min(d[k]['review'][i],key=int),d[k]['choice'] if i==2 else '-')

if __name__=='__main__':check()

"""Run beside sds_registry.py with the same optional registry snapshot."""
import contextlib, io, csv
from collections import Counter
from decimal import Decimal as D
from itertools import combinations
with contextlib.redirect_stdout(io.StringIO()) as out:
    import sds_registry as base

with open('sds_registry.tsv') as f:
    assert f.read().splitlines()==out.getvalue().splitlines(), "Reconcile cohort drift first"

def values(o,c):
    cat,=c['categories']
    x={r['groupId']:D(r['value']) for r in cat['measurements']}
    return {g['title']:x[g['id']] for g in o['groups']}

def separated(a,b):
    return 2*abs(a-b)>sum(D(1).scaleb(x.as_tuple().exponent) for x in (a,b))

def check(os):
    print(Counter(tuple(a['groupIds']) for o in os for a in o.get('analyses',[])))
    for i in (0,1,2,8):
        o=os[i]
        assert [g['id'] for g in o['groups']]==['OG000','OG001','OG002']
        assert [g['title'].split()[0] for g in o['groups']]==['Brexpiprazole','Seroquel','Placebo']
        for k,c in enumerate(o['classes']):
            b,q,p=values(o,c).values()
            x,y=o['analyses'][2*k:2*k+2]
            assert x['groupIds']==['OG000','OG001'] and y['groupIds']==['OG001','OG002']
            l,r=D(x['paramValue']),D(y['paramValue'])
            assert abs(b-p-l)<=D('.015')<abs(b-q-l)
            assert abs(q-p-r)<=D('.015')
            print(i,k,l,b-q,b-p,r,q-p)

cohort={r['nct'] for r in csv.DictReader(io.StringIO(out.getvalue()),delimiter='\t')}
pairs, trials=Counter(),Counter()
for t in base.result['studies']:
    n=t['protocolSection']['identificationModule']['nctId']
    if n not in cohort: continue
    cohort.remove(n)
    os=t['resultsSection']['outcomeMeasuresModule']['outcomeMeasures']
    if n=='NCT01727726': check(os)
    m=base.first(os,r'montgomery|madrs')
    s=base.first(os,r'sheehan disability|\bSDS\b')
    assert len(m['classes'])==1
    assert len(s['classes'])==1 or s['classes'][-1]['title']=='SDS Total Score'
    a,b=[values(o,o['classes'][-1]) for o in (m,s)]
    flags=set()
    for u,v in combinations(a,2):
        d=(a[u]-a[v])*(b[u]-b[v])
        equal=all(base.counts(m)[g]==base.counts(s)[g] for g in (u,v))
        kind='tie' if not d else 'same' if d>0 else 'opposite'
        pairs[equal,kind]+=1
        flags.add(kind)
        if d<0 and all(separated(x[u],x[v]) for x in (a,b)):
            pairs[equal,'clear opposite']+=1
            flags.add('clear opposite')
    trials.update(flags)
assert not cohort
print(pairs,trials)

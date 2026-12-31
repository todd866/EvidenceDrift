"""Structured access to numerical comparisons. No inference of selective reporting."""
from collections import Counter
from decimal import Decimal, InvalidOperation
from math import sqrt
from posted_fetch import Path, source, key, read, hashlib

def number(x):
    try:
        d=Decimal(str(x).strip())
        return d if d.is_finite() else None
    except InvalidOperation:
        return None

def table(m):
    groups={g['id'] for g in m.get('groups',[])}
    cells=any(len({z['groupId'] for z in c.get('measurements',[])
                   if z.get('groupId') in groups and number(z.get('value')) is not None})>=2
              for cl in m.get('classes',[]) for c in cl.get('categories',[]))
    stats=False
    estimates=False
    intervals=[]
    for a in m.get('analyses',[]):
        ids=set(a.get('groupIds',[]))
        if len(ids)<2 or not ids<=groups:
            continue
        p=number(str(a.get('pValue','')).strip().lstrip('<>=≤≥'))
        v,lo,hi=[number(a.get(k)) for k in ('paramValue','ciLowerLimit','ciUpperLimit')]
        estimates |= v is not None
        stats |= estimates or (p is not None and 0<=p<=1)
        if a.get('ciNumSides')=='TWO_SIDED' and None not in (lo,hi,v):
            intervals.append((lo,v,hi,a.get('paramType'),a.get('ciPctValue')))
    return cells,stats,estimates,intervals

def inspect(x):
    ms=[m for m in x.get('resultsSection',{}).get('outcomeMeasuresModule',{}).get('outcomeMeasures',[]) if m['type']=='PRIMARY']
    ts=list(map(table,ms))
    intervals=[i for t in ts for i in t[3]]
    flags=[i for i in intervals if not i[0]<=i[1]<=i[2]]
    return dict(primary=bool(ms),cells=any(t[0] for t in ts),stats=any(t[1] for t in ts),
                estimate=any(t[2] for t in ts),interval=bool(intervals),
                first=bool(ts and ts[0][3]),every=bool(ts) and all(t[3] for t in ts),
                level=any(i[4]=='95' for i in intervals)),intervals,flags

def run():
    annual,items,posted=source()
    linked=set(read('literal.json'))
    original={key(x):x for x in items}
    prior={key(x):x for f in Path('linked').glob('*.json') for x in read(f)['studies']}
    records=[x for f in sorted(Path('posted').glob('*.json')) for x in read(f)['studies']]
    assert sorted(map(key,records))==posted
    drift=Counter()
    results={}
    good=[]
    intervals=Counter()
    for x in records:
        k=key(x)
        cur=x['protocolSection']
        for field in ('primaryCompletionDateStruct','resultsFirstPostDateStruct'):
            if cur['statusModule'].get(field)!=original[k]['protocolSection']['statusModule'].get(field):
                drift[field]+=1
        if cur.get('outcomesModule')!=prior[k]['protocolSection'].get('outcomesModule'):
            drift['primary_fields']+=1
        if not x.get('hasResults'): drift['lost']+=1
        if 'outcomeMeasuresModule' not in x.get('resultsSection',{}): drift['no_module']+=1
        results[k],iv,flags=inspect(x)
        intervals.update({'total':len(iv),'outside_or_inverted':len(flags),'inverted':sum(i[0]>i[2] for i in iv)})
        if flags: print('flag',k,*flags[:3])
        elif iv: good.append(k)
    print('changed or missing',drift,'intervals',intervals)
    names=list(results[posted[0]])
    print('group n',*names)
    for name,ids in [('posted',posted),('linked',set(posted)&linked),('other',set(posted)-linked)]:
        print(name,len(ids),*[sum(results[k][field] for k in ids) for field in names])
    N=Counter(x['protocolSection']['statusModule']['primaryCompletionDateStruct']['date'][:4] for x in items
              if x['protocolSection']['designModule']['designInfo'].get('primaryPurpose')=='TREATMENT')
    print('year sizes',sorted(N.items()))
    print('weighted proportion and approximate 95% limits over treatment frame')
    for field in ['posted']+names:
        z=var=0
        for y,ids in annual.items():
            n=len(ids)
            p=sum(k in results and (field=='posted' or results[k][field]) for k in ids)/n
            w=N[y]/sum(N.values())
            z+=w*p
            var+=w*w*(1-n/N[y])*p*(1-p)/(n-1)
        print(field,*[round(a,5) for a in (z,z-1.96*sqrt(var),z+1.96*sqrt(var))])
    rank=lambda k:hashlib.sha256(('posted-check-v1/'+k).encode()).digest()
    print('controls',*sorted(good,key=rank)[:3])

if __name__=='__main__':
    run()

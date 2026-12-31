"""Study-level and edge-level replication, retaining uncertain date comparisons."""
from collections import defaultdict
import csv,sys
from pathlib import Path
from statistics import mean
from linked import earlier,read
from crosslinks_fetch import SEARCH


def build(studies,pubs,exclude):
    pairs=defaultdict(set)
    dates={}
    scopes=defaultdict(set)
    for term,sub in studies.items():
        for k,p in sub.items():
            if k in exclude:
                continue
            start=p.get('statusModule',{}).get('startDateStruct',{}).get('date','')
            if dates.setdefault(k,start)!=start:
                raise ValueError('start mismatch')
            scopes[k].add(term)
            for x in p['referencesModule']['references']:
                if x.get('type') in ('RESULT','DERIVED') and x.get('pmid'):
                    pairs[k,x['pmid']].add(x['type'])
    for (k,pmid),routes in sorted(pairs.items()):
        dt=pubs.get(pmid,'')
        start=dates[k]
        yield dict(study=k,pmid=pmid,search='|'.join(sorted(scopes[k])),
                   route='+'.join(sorted(routes)),start=start,published=dt,
                   relation=earlier(dt,start),
                   gap=int(bool(dt and start and int(start[:4])-int(dt[:4])>=2)))


def group(rows,route):
    g=defaultdict(list)
    for r in rows:
        if route in r['route']:
            g[r['study']].append(r)
    return g


def stats(g):
    rows=[r for sub in g.values() for r in sub]
    early=[r for r in rows if r['relation']=='<']
    fractions=[sum(r['relation']=='<' for r in sub)/len(sub) for sub in g.values()]
    return dict(trials=len(g),edges=len(rows),papers=len({r['pmid'] for r in rows}),
                early=len(early),early_papers=len({r['pmid'] for r in early}),
                affected=sum(f>0 for f in fractions),all_early=sum(f==1 for f in fractions),
                unknown=sum(r['relation']=='?' for r in rows),gap=sum(int(r['gap']) for r in rows),
                equal=round(100*mean(fractions),3) if fractions else None)


def report(rows):
    print('dual',sum('+' in r['route'] for r in rows))
    for term in [*SEARCH,'union']:
        sub=[r for r in rows if term=='union' or term in r['search'].split('|')]
        for mode in ('RESULT','DERIVED'):
            print(term,mode,*stats(group(sub,mode)).values())
    a,b=group(rows,'RESULT'),group(rows,'DERIVED')
    common=a.keys() & b.keys()
    print('capped',stats({k:v for k,v in a.items() if len(v)<=5}))
    for g in (a,b):
        print('shared',stats({k:g[k] for k in common}))
    print('discordance',sum(any(x['relation']=='<' for x in a[k]) and
              not any(x['relation']=='<' for x in b[k]) for k in common),
          sum(any(x['relation']=='<' for x in b[k]) and
              not any(x['relation']=='<' for x in a[k]) for k in common))


if __name__=='__main__':
    root=Path(sys.argv[1])
    studies,pubs=read(root/'cl1.json','8981759f2d57afff08c4ec3264fd0e207cfe13525cce3b99a9f01ca03584a1be')
    with open('first.csv') as f:
        old={r['study'] for r in csv.DictReader(f)}
    ids=set().union(*(set(d) for d in studies.values()))
    print('studies, overlap',len(ids),len(ids&old))
    rows=list(build(studies,pubs,old))
    with (root/'crosslinks.csv').open('w') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n')
        w.writeheader()
        w.writerows(rows)
    report(rows)


def examples(rows):
    g=group(rows,'RESULT')
    x=min(g,key=lambda k:(-sum(y['relation']=='<' for y in g[k]),k))
    z=min((k for k in g if len(g[k])==1 and g[k][0]['relation']=='<'),
          key=lambda k:(int(g[k][0]['published'][:4])-int(g[k][0]['start'][:4]),k))
    return x,z

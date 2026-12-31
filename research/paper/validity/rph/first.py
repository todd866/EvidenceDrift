"""Bound timing of the public record without backdating the current endpoints."""
import calendar,csv,hashlib,json,sys
from collections import Counter,defaultdict
from datetime import date
from pathlib import Path
from statistics import mean
from intent import tags,groups,describe

HASH='aa98bb1a9c8b657746229b974ed9e67ae0bb26ee63abc03239359a6e90431f73'


def span(value):
    a=list(map(int,value.split('-')))
    if len(a)==3:
        return date(*a),date(*a)
    if len(a)==2:
        return date(*a,1),date(*a,calendar.monthrange(*a)[1])
    if len(a)==1:
        return date(*a,1,1),date(*a,12,31)
    raise ValueError(value)


def timing(value,start,end):
    a,b=span(value)
    if start and b<span(start)[0]:
        return 'before'
    if end and a>span(end)[1]:
        return 'after'
    if start and end and a>span(start)[1] and b<span(end)[0]:
        return 'during'
    return 'unclear'


def join(raw):
    if hashlib.sha256(raw).hexdigest()!=HASH:
        raise ValueError('frame changed')
    d=json.loads(raw)
    with Path(__file__).with_name('intent.csv').open() as f:
        base={r['study']:r for r in csv.DictReader(f)}
    if d.keys()!=base.keys():
        raise ValueError('different trials')
    for key,r in d.items():
        row={k:int(v) for k,v in base[key].items() if k!='study'}
        p=r['protocolSection']
        sp=p['sponsorCollaboratorsModule']['leadSponsor']
        sm=p['statusModule']
        def field(name):
            return sm.get(name+'DateStruct',{}).get('date','')
        post=field('studyFirstPost')
        start=field('start')
        qc=sm.get('studyFirstSubmitQcDate','')
        end=field('primaryCompletion')
        primary=any('L' in tags(o['measure']) for o in
                    p.get('outcomesModule',{}).get('primaryOutcomes',[]))
        if (row['primary']!=primary or row['industry']!=(sp['class']=='INDUSTRY')
            or row['posted']!=r['hasResults'] or row['year']!=int(field('completion')[:4])):
            raise ValueError(key)
        yield dict(study=key,**row,sponsor=' '.join(sp['name'].casefold().split()),
                   start=start,primary_end=end,posted_on=post,submitted_on=sm['studyFirstSubmitDate'],
                   last_post=field('lastUpdatePost'),actual=int(sm['studyFirstPostDateStruct']['type']=='ACTUAL'),
                   first=timing(post,start,end),submission=timing(sm['studyFirstSubmitDate'],start,end),
                   qc_date=qc,qc=timing(qc,start,end) if qc else 'unclear',
                   same=int(post==field('lastUpdatePost')))


def sponsors(rows):
    g=defaultdict(list)
    for r in rows:
        g[r['sponsor']].append(r['primary'])
    return len(g),max(map(len,g.values())),round(100*mean(map(mean,g.values())),3)


def deletions(rows):
    diffs=[]
    for name in {r['sponsor'] for r in rows}:
        (a,n),(b,m)=groups([r for r in rows if r['sponsor']!=name],'primary')
        if n*m:
            diffs.append(100*(a/n-b/m))
    return round(min(diffs),3),round(max(diffs),3)


def report(rows):
    print('actual timing',Counter((r['actual'],r['first']) for r in rows))
    print('transition',Counter((r['submission'],r['qc'],r['first']) for r in rows))
    print('last',Counter(timing(r['last_post'],r['start'],r['primary_end'])
                         for r in rows if r['first']=='before'))
    for k in ('first','submission','qc'):
        print(k,[(t,groups([r for r in rows if r[k]==t],'primary'))
                 for t in ('before','during','after','unclear')])
    for key,f in [('all',lambda r:True),('before',lambda r:r['first']=='before'),
                  ('actual before',lambda r:r['actual'] and r['first']=='before'),
                  ('same',lambda r:r['same']),('same before',lambda r:r['same'] and r['first']=='before'),
                  ('after study',lambda r:span(r['posted_on'])[0].year>r['year'])]:
        pool=list(filter(f,rows))
        print(key,describe(pool,'primary'))
        if all(any(r['industry']==i for r in pool) for i in (1,0)):
            print([sponsors([r for r in pool if r['industry']==i]) for i in (1,0)],deletions(pool))
    print('same timing',Counter(r['first'] for r in rows if r['same']))


if __name__=='__main__':
    rows=list(join(Path(sys.argv[1]).read_bytes()))
    names={s:i for i,s in enumerate(sorted({r['sponsor'] for r in rows}))}
    with open(sys.argv[2],'w') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n')
        w.writeheader()
        w.writerows(dict(r,sponsor=names[r['sponsor']]) for r in rows)
    report(rows)

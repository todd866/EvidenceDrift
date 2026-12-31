"""Map timestamp leads. Dates from Europe PMC can be imputed to first day."""
import hashlib,json,csv,re,sys
from pathlib import Path
from collections import Counter,defaultdict
from linked_fetch import links
from first import span


def earlier(value,ref):
    if not value or not ref:
        return '?'
    if value.endswith('-01-01'):
        value=value[:4]
    elif value.endswith('-01'):
        value=value[:7]
    lo,hi=span(value)
    a,b=span(ref)
    return '<' if hi<a else '>' if lo>b else '?'


def index(d,e,cohort):
    labels=defaultdict(set)
    for k in cohort:
        for x in links(d,k):
            labels[k,'MED:'+x['pmid']].add(x['type'])
    for uid,p in e.items():
        if p.get('TITLE_ABS'):
            for k in set(re.findall(r'NCT\d{8}',(p['title']+' '+p['abstractText']).upper())):
                if k in cohort:
                    labels[k,uid].add('TEXT')
    for (k,uid),routes in sorted(labels.items()):
        row=cohort[k]
        p=e.get(uid,{})
        when=p.get('firstPublicationDate','')
        yield dict(study=k,ref=uid,route='+'.join(sorted(routes)),date=when,
                   **{field:earlier(when,row[field]) for field in
                      ('submitted_on','posted_on','start','primary_end')})


def read(path,digest):
    raw=path.read_bytes()
    if hashlib.sha256(raw).hexdigest()!=digest:
        raise ValueError('new source, repeat adjudication')
    return json.loads(raw)


def report(rows):
    for flag in ('RESULT','DERIVED','TEXT',''):
        sub=[r for r in rows if flag in r['route']]
        print(flag,len(sub),len(set(r['study'] for r in sub)),
              sum(not r['date'] for r in sub),
              [sum(r[f]=='<' for r in sub) for f in ('submitted_on','posted_on','start','primary_end')])


if __name__=='__main__':
    folder=Path(sys.argv[1])
    d=read(folder/'linked_v1.json','c920258e6846ec2e0e83ac2c1258457886d4ea9a77be54789d8135a211baf0ad')
    e=read(folder/'linked_epmc.json','a06f5b538be65b2faf0012593e324af683864ab697758e81311ad1ff0c9298c2')
    with open('first.csv') as f:
        cohort={r['study']:r for r in csv.DictReader(f) if r['reproductive']=='1'}
    if not cohort.keys()<=d.keys():
        raise ValueError('cohort')
    rows=list(index(d,e,cohort))
    report(rows)
    with open(folder/'linked.csv','w') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n')
        w.writeheader()
        w.writerows(rows)

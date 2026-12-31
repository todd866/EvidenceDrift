"""Keep linkage separate from adjudication. One edge per trial and PMID."""
from collections import defaultdict
import csv
import hashlib
import html
import json
from pathlib import Path
import re
import sys

BIRTH=re.compile(r'\blive[\s-]*(?:birth|born)',re.I)


def plain(s):
    # Remove tags before decoding entities. A literal '<' in a p-value
    # must not consume text up to a subsequent '>' or closing tag.
    return ' '.join(html.unescape(re.sub(r'</?[A-Za-z][^<>]*>', ' ', s or '')).split())


def links(studies,articles):
    edges=defaultdict(set)
    for key,record in studies.items():
        for ref in record.get('referencesModule',{}).get('references',[]):
            if ref.get('type') in ('RESULT','DERIVED') and ref.get('pmid'):
                edges[key,ref['pmid']].add(ref['type'])
    for pmid,art in articles.items():
        for key in re.findall(r'\bNCT\d{8}\b',plain(art.get('abstractText')).upper()):
            if key in studies:
                edges[key,pmid].add('ABSTRACT')
    for (key,pmid),via in sorted(edges.items()):
        a=articles.get(pmid,{})
        abstract=plain(a.get('abstractText'))
        yield dict(nct=key,pmid=pmid,via='+'.join(sorted(via)),
                   abstract=int(bool(abstract)),live=int(bool(BIRTH.search(abstract))),
                   sha=hashlib.sha256(abstract.encode()).hexdigest() if abstract else '')


def inspect(studies,articles):
    for i,r in enumerate(x for x in links(studies,articles) if x['live']):
        a=articles[r['pmid']]
        s=plain(a['abstractText'])
        matches=list(BIRTH.finditer(s))
        m=max(matches,key=lambda m:sum(c.isdigit() for c in s[m.start()-30:m.end()+95]))
        print(i,r['pmid'],r['nct'],a['title'][:37],s[max(0,m.start()-35):m.end()+98])


if __name__=='__main__':
    args=json.loads(Path(sys.argv[1]).read_bytes())
    if len(sys.argv)>2:
        inspect(*args)
    else:
        rows=list(links(*args))
        out=csv.DictWriter(sys.stdout,list(rows[0]),lineterminator='\n')
        out.writeheader()
        out.writerows(rows)

"""Separate index links, bibliographic identity, in-text use and manual scope review."""
import csv
import hashlib
import json
import sys
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

TARGET = '10.1002/hec.3900'
TITLE = 'information presentation and consumer choice'
ROLES = {'pregnancy_variability':'interindividual variability',
         'pregnancy_outcomes':'relatively unsatisfactory',
         'repeat_affordability':'more than one ART cycle',
         'presentation':'information is presented',
         'awareness':'Internet access'}


def text(node):
    return ' '.join(''.join(node.itertext()).split())


def contexts(doc, doi=TARGET, title=TITLE):
    refs = {r.attrib['id'] for r in doc.iter('ref')
            if doi.lower() in text(r).lower() or title.lower() in text(r).lower()}
    hits = []
    def scan(node, context=None, table=None):
        if node.tag == 'tr':
            table = node
        if node.tag in ('p','caption','list-item','td','fn'):
            context = node
        if node.tag == 'xref' and refs.intersection(node.get('rid','').split()):
            selected = table if table is not None else context
            if selected is None:
                raise ValueError('inspect unhandled context')
            hits.append(text(selected))
        for child in node:
            scan(child, context, table)
    scan(doc.find('body'))
    return refs,hits


def fetch(root,row):
    key = row['xml']
    url = ('https://populationandeconomics.pensoft.net/article/59062/download/xml/'
           if key=='popecon59062' else
           f'https://www.ebi.ac.uk/europepmc/webservices/rest/{key}/fullTextXML')
    path = root/(key+'.xml')
    data = path.read_bytes() if path.exists() else urllib.request.urlopen(url,timeout=90).read()
    if hashlib.sha256(data).hexdigest()!=row['sha256']:
        raise ValueError(f'{key} snapshot changed, recheck annotations')
    if not path.exists():
        path.write_bytes(data)
    return ET.fromstring(data)


def audit(root,row):
    if row['xml']=='-':
        if row['role']!='unread':
            raise ValueError('no full text')
        return ['unread','','']
    doc = fetch(root,row)
    if row['doi'] not in {text(e).lower() for e in doc.findall('.//article-id')}:
        raise ValueError('citing DOI mismatch')
    refs,hits = contexts(doc)
    if refs != set(row['ref'].split())-{'-'} or len(hits)!=int(row['context_count']):
        raise ValueError((row['doi'],refs,len(hits)))
    if not refs:
        if row['role']!='unconfirmed':
            raise ValueError('missing reference')
        return ['unconfirmed',0,'']
    if not any(ROLES[row['role']].lower() in t.lower() for t in hits):
        raise ValueError('manual annotation needs review')
    return ['located',len(hits),hashlib.sha256(json.dumps(hits).encode()).hexdigest()]


def records():
    with Path(__file__).with_name('citation_scope.tsv').open() as f:
        return list(csv.DictReader(f,delimiter='\t'))


def refresh():
    # Live discovery is separate from snapshot replay. Never silently change the cohort.
    def get(url):
        return json.load(urllib.request.urlopen(url,timeout=45))
    result = get('https://api.openalex.org/works?filter=cites:W2256436066&select=doi&per_page=200')
    if result['meta']['count'] != len(result['results']):
        raise ValueError('paginate before interpreting the cohort')
    found = {r['doi'].split('doi.org/')[-1].lower() for r in result['results'] if r['doi']}
    saved = {r['doi'] for r in records()}
    print('added',sorted(found-saved),'missing',sorted(saved-found),'total',result['meta']['count'])
    for d in sorted(saved):
        refs = get('https://api.crossref.org/works/'+d)['message'].get('reference',[])
        print(d,len(refs),sum(r.get('DOI','').lower()==TARGET for r in refs),
              sum(TITLE in str(r).lower() for r in refs))


if __name__=='__main__':
    if sys.argv[1]=='--refresh':
        refresh()
    else:
        w = csv.writer(sys.stdout,lineterminator='\n')
        w.writerow(['doi','role','status','mentions','context_sha256'])
        for row in records():
            w.writerow([row['doi'],row['role'],*audit(Path(sys.argv[1]),row)])

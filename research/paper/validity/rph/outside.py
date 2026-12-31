"""PubMed indexed plain language coverage, batch-resumable and source pinned."""
from collections import Counter
import json
from pathlib import Path
import sys
import time
from urllib.parse import urlencode
from urllib.request import urlopen
import xml.etree.ElementTree as ET
from hta import digest

QUERY='(noninferiority[tiab] OR non-inferiority[tiab]) AND randomized controlled trial[pt] AND 2020:2025[dp] NOT "Health Technol Assess"[jour]'
BASE='https://eutils.ncbi.nlm.nih.gov/entrez/eutils/'


def get(method,**opts):
    for attempt in range(4):
        time.sleep(0.5+attempt*3)
        try:
            with urlopen(BASE+method+'.fcgi?'+urlencode(dict(db='pubmed',**opts)),timeout=60) as r:
                return r.read()
        except OSError:
            if attempt==3:
                raise


def records(xml,ids):
    def body(el):
        return ' '.join(' '.join(''.join(t.itertext()) for t in el.findall('AbstractText')).split())
    result={}
    for rec in ET.fromstring(xml).findall('PubmedArticle/MedlineCitation'):
        pid=rec.findtext('PMID')
        tech=rec.find('Article/Abstract')
        lay=rec.findall("OtherAbstract[@Type='plain-language-summary'][@Language='eng']")
        if pid in result:
            raise ValueError('duplicate')
        if len(lay)>1:
            raise ValueError('check multiple summaries '+pid)
        pair=[body(tech),body(lay[0])] if tech is not None and lay else []
        result[pid]=[rec.findtext('MedlineJournalInfo/MedlineTA'),
                     int(rec.find('Article/GrantList/Grant') is not None),
                     pair if pair and all(pair) else []]
    if sorted(result)!=sorted(ids):
        raise ValueError('unmatched ids')
    return result


def collect(root):
    frame=root/'ids.json'
    if not frame.exists():
        r=json.loads(get('esearch',term=QUERY,retmax=9999,retmode='json'))['esearchresult']
        if len(set(r['idlist']))!=int(r['count']):
            raise ValueError('incomplete')
        frame.write_text(json.dumps(sorted(r['idlist'])))
    ids=json.loads(frame.read_text())
    d={}
    for start in range(0,len(ids),150):
        f=root/f'b{start}.json'
        batch=ids[start:start+150]
        if not f.exists():
            z=records(get('efetch',id=','.join(batch),retmode='xml'),batch)
            f.with_suffix('.part').write_text(json.dumps(z))
            f.with_suffix('.part').replace(f)
        z=json.loads(f.read_text())
        if sorted(z)!=batch:
            raise ValueError('frame changed')
        d.update(z)
        print(len(d),sum(bool(v[2]) for v in d.values()),flush=True)
    return d


def aggregate(d):
    counts=Counter((j,g,int(bool(pair))) for j,g,pair in d.values())
    return dict(coverage=sorted([*k,v] for k,v in counts.items()),
                pairs={p:[j,g,digest(pair)] for p,(j,g,pair) in sorted(d.items()) if pair})


if __name__=='__main__':
    root=Path(sys.argv[1])
    root.mkdir(exist_ok=True)
    data=collect(root)
    (root/'coverage.json').write_text(json.dumps(aggregate(data),sort_keys=True))


def replay():
    import csv
    from hta import fetch
    from bleeding import check
    source=Path(__file__)
    snap=json.loads(source.with_suffix('.json').read_text())
    ids=sorted(snap['pairs'])
    pairs=fetch(ids)
    for p in ids:
        if digest(pairs[p])!=snap['pairs'][p][2]:
            raise ValueError('source drift '+p)
    with source.with_suffix('.tsv').open() as f:
        rows=list(csv.DictReader(f,delimiter='\t'))
    if [r['pmid'] for r in rows]!=ids:
        raise ValueError('missing review')
    cov=Counter()
    for j,g,l,n in snap['coverage']:
        cov[g,l]+=n
    if Counter((j,g) for j,g,h in snap['pairs'].values())!=Counter(
            {(j,g):n for j,g,l,n in snap['coverage'] if l}):
        raise ValueError('pair counts')
    print(cov,Counter((r['status'],r['lay']) for r in rows))
    check(pairs['39279689'][0])

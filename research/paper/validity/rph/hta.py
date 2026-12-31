"""Paired technical and lay texts. Keep source text out of git."""
import json, re, sys
import xml.etree.ElementTree as ET
from urllib.request import urlopen
from urllib.parse import urlencode
from pathlib import Path
from hashlib import sha256

QUERY=('SRC:MED AND JOURNAL:"Health Technol Assess" AND '
       '(ABSTRACT:"non-inferiority" OR ABSTRACT:"noninferiority") '
       'AND FIRST_PDATE:[2020-01-01 TO 2025-12-31]')


def search():
    url='https://www.ebi.ac.uk/europepmc/webservices/rest/search?'
    with urlopen(url+urlencode(dict(query=QUERY,format='json',pageSize=500)),timeout=45) as r:
        result=json.load(r)
    ids=sorted({v['id'] for v in result['resultList']['result']})
    if len(ids)!=result['hitCount']:
        raise ValueError('paginate or check duplicates')
    return ids


def extract(root):
    def body(el):
        return ' '.join(' '.join(''.join(t.itertext()) for t in el.findall('AbstractText')).split())
    for article in root.findall('PubmedArticle/MedlineCitation'):
        pid=article.findtext('PMID')
        lay=article.findall("OtherAbstract[@Type='plain-language-summary'][@Language='eng']")
        if len(lay)>1:
            raise ValueError(pid)
        yield pid,(body(article.find('Article/Abstract')),body(lay[0]) if lay else '')


def fetch(ids):
    url='https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?'
    with urlopen(url+urlencode(dict(db='pubmed',id=','.join(ids),retmode='xml')),timeout=50) as r:
        d=dict(extract(ET.parse(r)))
    if sorted(d)!=sorted(ids):
        raise ValueError('record mismatch')
    return d


def digest(pair):
    return sha256('\n'.join(pair).encode()).hexdigest()


if __name__=='__main__':
    if sys.argv[1]=='discover':
        ids=search()
        d=fetch(ids)
        print(len(d),sum(bool(l) for t,l in d.values()))
        Path(sys.argv[2]).write_text(json.dumps({p:d[p] for p in ids}))


def verify(rows,d):
    from collections import Counter
    counts=Counter()
    if len(rows)!=len(d) or len(set(r[0] for r in rows))!=len(d):
        raise ValueError('incomplete frame')
    for pid,technical,lay,m,c,hashval,note in rows:
        if pid not in d or digest(d[pid])!=hashval:
            raise ValueError('recheck '+pid)
        if technical not in ('met','failed','mixed','exclude','unclear') or lay not in ('P','U','M','S','D','-'):
            raise ValueError('bad label')
        if (technical=='exclude')!=(lay=='-') or not note or m not in ('0','1','-') or c not in ('0','1','-'):
            raise ValueError('bad review')
        counts[technical,lay]+=1
    return counts


def numerics(d):
    a=d['38512064'][0]
    if not all(t in a for t in ('n = 53','13.3% and 17.7%', 'difference = 3.7%',
                                '0.11 to 0.22','0.04 to 0.148')):
        raise ValueError('check EASI')
    if '0.19 points (two-sided 90% CI -0.33 to -0.05 points)' not in d['32202490'][0]:
        raise ValueError('check PACE')
    print('possible counts',possible(53,177))
    for e,n,c,k in [(15,61,9,64),(9,53,8,60)]:
        print('early, usual, delta',*(round(100*x,3) for x in (e/n,c/k,e/n-c/k)))


def possible(n,tenths):
    # Exact nearest tenth percent, half up.
    return [i for i in range(n+1) if (2*tenths-1)*n<=2000*i<(2*tenths+1)*n]


if __name__=='__main__' and sys.argv[1]=='replay':
    import csv
    with Path(__file__).with_suffix('.tsv').open() as f:
        rows=list(csv.reader(f,delimiter='\t'))[1:]
    d=fetch([r[0] for r in rows])
    print(verify(rows,d))
    numerics(d)

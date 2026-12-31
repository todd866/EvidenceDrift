from pathlib import Path
import requests, json, re, time, sys, hashlib
import xml.etree.ElementTree as ET
from concurrent.futures import ThreadPoolExecutor
from collections import Counter

root = Path(sys.argv[1]) / 'bib25'
root.mkdir(exist_ok=True)
api = 'https://www.ebi.ac.uk/europepmc/webservices/rest/search'
query = 'JOURNAL:"Front Psychiatry" AND TITLE:depression AND OPEN_ACCESS:Y AND PUB_YEAR:2025'

def search(q):
    r = requests.get(api, params=dict(query=q, format='json', pageSize=1000), timeout=35)
    r.raise_for_status()
    a = r.json()
    rows = a['resultList']['result']
    assert a['hitCount'] == len(rows)
    return rows

# Frozen Europe PMC query above, including eCollection year assignments.
ids = Path(__file__).with_suffix('.ids').read_text().splitlines()
assert len(ids) == len(set(ids)) == 338

def extract(p):
    path = root / (p + '.xml')
    if not path.exists():
        r = requests.get(f'https://pmc-oa-opendata.s3.amazonaws.com/{p}.1/{p}.1.xml', timeout=40)
        r.raise_for_status()
        ET.fromstring(r.content)
        path.write_bytes(r.content)
    rows = []
    for ref in ET.parse(path).findall('.//ref-list/ref'):
        def val(tag):
            node = ref.find('.//' + tag)
            return '' if node is None else ' '.join(''.join(node.itertext()).split())
        rows.append((p, ref.get('id'), val('article-title'), val('pub-id[@pub-id-type="doi"]').lower(),
                     val('pub-id[@pub-id-type="pmid"]'), val('source'), val('year')))
    return rows

with ThreadPoolExecutor(5) as pool:
    jobs = [pool.submit(extract, p) for p in ids]
    rows = [row for job in jobs if not job.exception() for row in job.result()]
    for job in jobs:
        job.result()  # refuse partial retrieval
print(len(ids), len(rows), Counter((bool(t),bool(d),bool(m)) for p,i,t,d,m,s,y in rows))
(root/'refs.json').write_text(json.dumps(rows))


def lookup(q):
    cache = root / (hashlib.sha256(q.encode()).hexdigest()+'.json')
    if not cache.exists():
        for attempt in range(3):
            try:
                cache.write_text(json.dumps(search(q)))
                break
            except (requests.RequestException, ValueError):
                if attempt == 2:
                    raise
                time.sleep(3)
    return json.loads(cache.read_text())

def batches(values, size, key):
    keys = sorted(set(values))
    queries = [key+'('+' OR '.join(keys[i:i+size])+')' for i in range(0,len(keys),size)]
    with ThreadPoolExecutor(3) as pool:
        return [a for batch in pool.map(lookup, queries) for a in batch]

records = batches([m for _,_,t,_,m,_,_ in rows if t and m.isdigit()], 350, 'SRC:MED AND EXT_ID:')
byid = {r['id']: r for r in records}
print('MED',len(byid))
def tokens(t):
    return set(re.findall('[a-z0-9]+', t.lower()))

def check(index, mode):
    out = []
    for p,i,t,d,m,s,y in rows:
        if not t or (mode=='doi' and m in byid):
            continue
        a = index.get(m if mode=='pmid' else d)
        if not a or not a.get('title'):
            continue
        u = a['title']
        x,z = tokens(t),tokens(u)
        score = 2*len(x&z)/max(1,len(x)+len(z))
        out.append((score,p,i,t,d,m,u,a.get('doi',''),a.get('id')))
    out.sort()
    print(mode, len(out), 'below 0.5',sum(v[0]<.5 for v in out))
    (root/(mode+'.json')).write_text(json.dumps(out))
check(byid,'pmid')
other = ['"'+d+'"' for _,_,t,d,m,_,_ in rows if t and m not in byid and re.fullmatch(r'10\.[0-9]+/[^"\s]+',d)]
matches = batches(other,50,'DOI:')
check({r['doi'].lower():r for r in matches if r.get('doi')}, 'doi')

# Verify selected records against publisher-deposited metadata.
focus = {'PMC12815784','PMC12812551'}
def cross(v):
    score,p,i,t,d,m,u,dd,j = v
    path = root / (p+i+'.json')
    if not path.exists():
        time.sleep(2)
        r = requests.get('https://api.crossref.org/works/'+d, timeout=25)
        r.raise_for_status()
        path.write_bytes(r.content)
    a = json.loads(path.read_text())['message']
    assert a['DOI'].lower() == d == dd
    title = a['title'][0]
    print(p,i,m,d,t, '=>', title, 'MED:', u)

with ThreadPoolExecutor(1) as pool:
    list(pool.map(cross, [v for v in json.loads((root/'pmid.json').read_text())
                          if v[1] in focus and v[0]<.5]))

"""Freeze a Europe PMC result set and cache versioned open XML for screening."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.request import urlopen
from urllib.parse import urlencode
from xml.etree import ElementTree as ET
import gzip
import json
import re
import sys


QUERY = 'TITLE_ABS:SUCRA AND TITLE_ABS:"network meta-analysis" AND OPEN_ACCESS:Y AND FIRST_PDATE:[2025-01-01 TO 2025-12-31] AND IN_PMC:Y'


def freeze(base):
    base.mkdir(exist_ok=True)
    dest = base/'frame.json'
    if not dest.exists():
        url = 'https://www.ebi.ac.uk/europepmc/webservices/rest/search?' + urlencode(
            dict(query=QUERY,format='json',pageSize=1000))
        data = json.load(urlopen(url,timeout=45))
        if data['hitCount'] != len(data['resultList']['result']):
            raise ValueError("pagination required")
        dest.write_text(json.dumps(data))
    data = json.loads(dest.read_text())
    return data['resultList']['result']


def acquire(base,key):
    if not re.fullmatch(r"PMC\d+",key):
        raise ValueError(key)
    out = base/(key+'.xml.gz')
    if out.exists():
        return "cached"
    errors = []
    for origin in (f'https://pmc-oa-opendata.s3.amazonaws.com/{key}.1/{key}.1.xml',
                   f'https://www.ebi.ac.uk/europepmc/webservices/rest/{key}/fullTextXML'):
        try:
            with urlopen(origin,timeout=15) as r:
                raw = r.read()
            root = ET.fromstring(raw)
            ids = [x.text for x in root.findall('./front/article-meta/article-id')]
            if key not in ids and key[3:] not in ids:
                raise ValueError('identity mismatch')
            temp = out.with_suffix('.part')
            temp.write_bytes(gzip.compress(raw,mtime=0))
            temp.replace(out)
            return origin.split('/')[2]
        except Exception as e:
            errors.append(str(e)[:60])
    return str(errors)


def gather(base):
    from collections import Counter
    if '--refresh-search' in sys.argv:
        papers = freeze(base)
        keys = sorted(set(p['pmcid'] for p in papers if p.get('pmcid')))
    else:
        base.mkdir(exist_ok=True)
        keys = [line.split()[0] for line in Path(__file__).with_name('rank_frame.tsv').read_text().splitlines()]
    print(len(keys),flush=True)
    results = Counter()
    with ThreadPoolExecutor(max_workers=6) as pool:
        for i,res in enumerate(pool.map(lambda k:acquire(base,k),keys),1):
            results[res] += 1
            if i%100==0:
                print(i,results,flush=True)
    print(results)


if __name__ == '__main__':
    gather(Path(sys.argv[1]))

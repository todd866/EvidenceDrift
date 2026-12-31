"""Cache public bibliographic discovery and open XML for cost review propagation."""
import json
import sys
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import urlopen
from concurrent.futures import ThreadPoolExecutor
from xml.etree import ElementTree as ET
from time import sleep


def cached(path, url, decoder):
    if path.exists():
        return decoder(path.read_bytes())
    with urlopen(url,timeout=40) as r:
        raw = r.read()
    result = decoder(raw)
    temp = path.with_suffix('.part')
    temp.write_bytes(raw)
    temp.replace(path)
    return result


def discover(root):
    works = {}
    for page in range(20):
        url='https://api.openalex.org/works?'+urlencode(dict(filter='cites:W4322730891',
            select='ids,title',per_page=100,page=page+1))
        result=cached(root/f'page{page}.json',url,json.loads)
        for r in result['results']:
            ids=r['ids']
            works[ids['openalex'].split('/')[-1]]=(
                ids.get('doi','').split('doi.org/')[-1].lower(),
                ids.get('pmcid','').rstrip('/').split('/')[-1].removeprefix('PMC'))
        if not result['results'] or len(works)==result['meta']['count']:
            break
    if len(works)!=result['meta']['count']:
        raise ValueError('pagination changed')
    return works


def download(root,pmc):
    path=root/(pmc+'.xml')
    for url in (f'https://pmc-oa-opendata.s3.amazonaws.com/{pmc}.1/{pmc}.1.xml',
                f'https://www.ebi.ac.uk/europepmc/webservices/rest/{pmc}/fullTextXML'):
        try:
            cached(path,url,ET.fromstring)
            return True
        except (OSError,ET.ParseError):
            sleep(.5)
    return False


def main(root):
    root.mkdir(exist_ok=True)
    works=discover(root)
    ids=sorted({'PMC'+p for _,p in works.values() if p.isdecimal()})
    print('works and PMC',len(works),len(ids),flush=True)
    with ThreadPoolExecutor(max_workers=4) as pool:
        found=0
        for n,ok in enumerate(pool.map(lambda p:download(root,p),ids),1):
            found+=ok
            if n%25==0 or n==len(ids):
                print(n,found,flush=True)


if __name__=='__main__':
    main(Path(sys.argv[1]))

"""Trace direct Europe PMC citations to three prospective trials. No claim classifier."""
import argparse
import collections
import concurrent.futures
import json
from pathlib import Path
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from citation_context import locate

SEEDS = ('40875536','41779422','33637837')
BASE = 'https://www.ebi.ac.uk/europepmc/webservices/rest/'


def run(root, fetch=False, show=False):
    def read(name, url):
        path = root/name
        if fetch and not path.exists():
            with urllib.request.urlopen(url, timeout=22) as response:
                data = response.read()
            if name.endswith('.xml'):
                tree = ET.fromstring(data)
                if not any((node.text or '').removeprefix('PMC') == name[3:-4]
                           for node in tree.findall('.//article-meta/article-id')):
                    raise ValueError(name)
            else:
                json.loads(data)
            path.write_bytes(data)
        return path.read_bytes()

    edges = []
    for seed in SEEDS:
        data = json.loads(read('cite'+seed+'.json',BASE+'MED/'+seed+'/citations?format=json&pageSize=1000'))
        rows = data['citationList']['citation']
        assert len(rows) == data['hitCount']
        edges.extend((seed,r['source'],r['id']) for r in rows)
    assert len(edges)==len(set(edges))
    ids = {i for _,src,i in edges if src=='MED'}
    query = urllib.parse.urlencode(dict(query='SRC:MED AND EXT_ID:('+' OR '.join(sorted(ids))+')',
                                         format='json',pageSize=1000))
    meta = json.loads(read('aiciting.json',BASE+'search?'+query))
    lookup = {r['id']:r.get('pmcid') for r in meta['resultList']['result']}
    assert set(lookup)==ids
    def get(pmc):
        try:
            read(pmc+'.xml', f'https://pmc-oa-opendata.s3.amazonaws.com/{pmc}.1/{pmc}.1.xml')
        except (OSError, ValueError, ET.ParseError) as e:
            print(pmc,type(e).__name__,str(e)[:80])
    if fetch:
        with concurrent.futures.ThreadPoolExecutor(3) as pool:
            list(pool.map(get,sorted(set(lookup.values())-{None})))
    stats=collections.Counter()
    for seed,src,i in sorted(edges):
        pmc=lookup.get(i)
        if src!='MED':
            status='other_source'
        elif not pmc:
            status='no_pmc'
        elif not (root/(pmc+'.xml')).exists():
            status='unavailable'
        else:
            try:
                hits=list(locate((root/(pmc+'.xml')).read_bytes(),seed))
                status='linked' if any(h[1]=='linked' for h in hits) else 'check_manually'
                if show:
                    for n,kind,paragraph in hits:
                        print(seed,i,pmc,n,kind,paragraph)
            except ValueError:
                status='ref_unresolved'
        stats[seed,status]+=1
        if not show:
            print(seed,i,pmc or '-',status)
    print('unique',len({(s,i) for _,s,i in edges}),'edges',len(edges),sorted(stats.items()))

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('root',type=Path)
    parser.add_argument('--fetch',action='store_true')
    parser.add_argument('--show',action='store_true')
    a=parser.parse_args()
    run(a.root,a.fetch,a.show)

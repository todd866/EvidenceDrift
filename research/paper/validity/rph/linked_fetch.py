import csv,json,hashlib,sys,time
from pathlib import Path

API='https://www.ebi.ac.uk/europepmc/webservices/rest/search'


def collect(ids,terms,out):
    import requests
    publications={}
    for mode,values in [('EXT_ID',sorted(ids)),('TITLE_ABS',sorted(terms))]:
        for i in range(0,len(values),35):
            query=mode+':('+' OR '.join(values[i:i+35])+')'
            if mode=='EXT_ID':
                query+=' AND SRC:MED'
            for attempt in range(3):
                try:
                    r=requests.get(API,params=dict(query=query,format='json',pageSize=250,
                                                  resultType='core'),timeout=60)
                    r.raise_for_status()
                    data=r.json()
                    records=data['resultList']['result']
                    if len(records)!=data['hitCount']:
                        raise ValueError('pagination required')
                    break
                except (requests.RequestException,KeyError):
                    if attempt==2:
                        raise
                    time.sleep(3)
            for p in records:
                k=p['source']+':'+p['id']
                keep=publications.setdefault(k,{f:p.get(f,'') for f in
                    ['pmid','doi','title','abstractText','firstPublicationDate','pubYear','pmcid','pubTypeList']})
                keep[mode]=True
            time.sleep(.45)
    raw=json.dumps(publications,sort_keys=True,separators=(',',':')).encode()
    with out.open('xb') as f:
        f.write(raw)
    print(len(publications),len(raw),hashlib.sha256(raw).hexdigest())


def links(d,k):
    return [x for x in d[k]['protocolSection'].get('referencesModule',{}).get('references',[])
            if x['type'] in ('RESULT','DERIVED') and x.get('pmid')]


if __name__=='__main__':
    folder=Path(sys.argv[1])
    d=json.loads((folder/'linked_v1.json').read_bytes())
    with (folder/'first.csv').open() as f:
        keys=[r['study'] for r in csv.DictReader(f) if r['reproductive']=='1']
    collect({x['pmid'] for k in keys for x in links(d,k)},keys,folder/'linked_epmc.json')

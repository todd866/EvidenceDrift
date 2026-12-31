"""Join the frozen completed trial frame to MED abstracts by two routes."""
import csv
import json
from pathlib import Path
import sys
import time
from concurrent.futures import ThreadPoolExecutor
import requests
from crosslinks_fetch import CT,EPMC,get


def blocks(keys,n=40):
    for i in range(0,len(keys),n):
        yield keys[i:i+n]


def cached(path,url,q):
    if path.exists():
        return json.loads(path.read_text())
    data=get(url,q)
    if data.get('nextPageToken') or data.get('hitCount',0)>len(data.get('resultList',{}).get('result',[])):
        raise ValueError('truncated page')
    tmp=path.with_suffix('.part')
    tmp.write_text(json.dumps(data,sort_keys=True,separators=(',',':')))
    tmp.replace(path)
    time.sleep(.4)
    return data


def page(job):
    folder,kind,field,i,b=job
    query='SRC:MED AND ('+' OR '.join(field+':'+s for s in b)+')'
    try:
        data=cached(folder/f'birth_{kind}_{i}.json',EPMC,
                    dict(query=query,format='json',resultType='core',pageSize=500))
        if data['request']['queryString']!=query:
            raise ValueError('stale page')
        return data['resultList']['result']
    except requests.RequestException:
        if len(b)<=1:
            raise
        mid=len(b)//2
        return page((folder,kind,field,str(i)+'a',b[:mid]))+page((folder,kind,field,str(i)+'b',b[mid:]))


def fetch(folder):
    with Path(__file__).with_name('full_frame.csv').open() as f:
        ids=sorted(r['nct'] for r in csv.DictReader(f))
    studies={}
    articles={}
    for i,b in enumerate(blocks(ids)):
        q={'filter.ids':','.join(b),'fields':'NCTId,BriefTitle,ReferenceType,ReferencePMID','pageSize':100}
        data=cached(folder/f'birth_refs_{i}.json',CT,q)
        for v in data['studies']:
            p=v['protocolSection']
            studies[p['identificationModule']['nctId']]=p
    if set(studies)!=set(ids):
        raise ValueError('trial coverage')
    pmids=sorted({r['pmid'] for p in studies.values() for r in p.get('referencesModule',{}).get('references',[])
                  if r.get('pmid') and r.get('type') in ('RESULT','DERIVED')})
    print(len(studies),len(pmids),flush=True)
    for kind,keys,field in [('id',ids,'ABSTRACT'),('ref',pmids,'EXT_ID')]:
        jobs=[(folder,kind,field,i,b) for i,b in enumerate(blocks(keys))]
        with ThreadPoolExecutor(3) as pool:
            results=list(pool.map(page,jobs))
        for batch in results:
            for v in batch:
                articles[v['id']]={k:v.get(k,'') for k in ['title','doi','abstractText','pubYear','pubTypeList']}
        print(kind,len(articles),flush=True)
    return studies,articles


if __name__=='__main__':
    folder=Path(sys.argv[1])
    a,b=fetch(folder)
    (folder/'birth_join.json').write_text(json.dumps([a,b],sort_keys=True,separators=(',',':')))

"""Acquire clinical headings separately from the previously locked outcomes."""
from posted_fetch import read,key,Path,urlopen,urlencode,time,hashlib,json

def fetch():
    ids=sorted(sum(read('sample.json').values(),[]))
    assert len(set(ids))==len(ids)==1000
    Path('domains').mkdir(exist_ok=True)
    for i in range(0,len(ids),50):
        part=ids[i:i+50]
        path=Path('domains',f'{i:04}.json')
        params={'query.id':' OR '.join(part),'pageSize':55,
                'fields':'NCTId,ConditionBrowseModule,Condition,BriefTitle'}
        if not path.exists():
            for attempt in range(4):
                try:
                    time.sleep(1+attempt*3)
                    with urlopen('https://clinicaltrials.gov/api/v2/studies?'+urlencode(params),timeout=75) as r:
                        data=r.read()
                    assert sorted(map(key,json.loads(data)['studies']))==part
                    path.write_bytes(data)
                    break
                except Exception as e:
                    if getattr(e,'code',None)==400:
                        print(e.read()[:200])
                        raise
                    if attempt==3: raise
        assert sorted(map(key,read(path)['studies']))==part
        print(hashlib.sha256(path.read_bytes()).hexdigest(),path,flush=True)

if __name__=='__main__':
    fetch()

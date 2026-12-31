"""Acquire only public study-level results, with page digests."""
import hashlib, json, time
from pathlib import Path
from urllib.request import urlopen
from urllib.parse import urlencode

def read(f):
    return json.loads(Path(f).read_bytes())

def key(x):
    return x["protocolSection"]["identificationModule"]["nctId"]

def source():
    annual=read("sample.json")
    ids=set(sum(annual.values(),[]))
    assert len(ids)==1000 and all(len(v)==200 for v in annual.values())
    items=[x for f in Path('frame1').glob('*.json') for x in read(f)["studies"]]
    assert len(items)==len(set(map(key,items)))==50792
    posted=sorted(key(x) for x in items if key(x) in ids and x['hasResults'])
    assert len(posted)==264
    return annual,items,posted

def download(ids):
    Path("posted").mkdir(exist_ok=True)
    for j in range(0,len(ids),20):
        part=ids[j:j+20]
        target=Path(f"posted/{j:03}.json")
        url="https://clinicaltrials.gov/api/v2/studies?"+urlencode({
          "query.id":" OR ".join(part),"pageSize":25,
          "fields":"NCTId,HasResults,PrimaryCompletionDate,ResultsFirstPostDate,LastUpdatePostDate,PrimaryOutcomeMeasure,PrimaryOutcomeTimeFrame,OutcomeMeasuresModule"})
        if not target.exists():
            for attempt in range(4):
                try:
                    time.sleep(1+3*attempt)
                    with urlopen(url,timeout=90) as r:
                        data=r.read()
                    assert sorted(map(key,json.loads(data)['studies']))==part
                    target.write_bytes(data)
                    break
                except Exception as e:
                    if getattr(e,'code',0)==400:
                        print(e.read()[:250])
                        raise
                    if attempt==3: raise
        assert sorted(map(key,read(target)['studies']))==part
        print(hashlib.sha256(target.read_bytes()).hexdigest(),target,flush=True)

if __name__=='__main__':
    download(source()[2])

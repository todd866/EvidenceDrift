"""Generate candidates only. A reference attached to a trial can describe another question."""
from pathlib import Path
from collections import Counter
from urllib.request import urlopen
from urllib.parse import urlencode
import json,time

def get(ids):
    cache=Path("linked")
    cache.mkdir(exist_ok=True)
    for i in range(0,len(ids),40):
        part=ids[i:i+40]
        f=cache/f"{i:04}.json"
        if not f.exists():
            params={"query.id":" OR ".join(part),"fields":"NCTId,ReferencesModule,PrimaryOutcomeMeasure,PrimaryOutcomeTimeFrame,BriefTitle","pageSize":50}
            for j in range(5):
                try:
                    time.sleep(1+3*j)
                    with urlopen("https://clinicaltrials.gov/api/v2/studies?"+urlencode(params),timeout=50) as response:
                        data=response.read()
                    assert len(json.loads(data)["studies"])==len(part)
                    f.write_bytes(data)
                    break
                except Exception:
                    if j==4:raise
        r=[x["protocolSection"] for x in json.loads(f.read_bytes())["studies"]]
        assert sorted(x["identificationModule"]["nctId"] for x in r)==sorted(part)
        yield from r

if __name__=="__main__":
    ids=sum(json.loads(Path("sample.json").read_text()).values(),[])
    assert len(set(ids))==len(ids)==1000
    frame={x["protocolSection"]["identificationModule"]["nctId"]:x["hasResults"] for p in Path("frame1").glob("*.json") for x in json.loads(p.read_bytes())["studies"]}
    counts=Counter()
    articles={}
    for p in get(ids):
        k=p["identificationModule"]["nctId"]
        refs=p.get("referencesModule",{}).get("references",[])
        candidates=[x for x in refs if x.get("type") in ("RESULT","DERIVED")]
        pmids=sorted({x["pmid"] for x in candidates if x.get("pmid")})
        counts[frame[k],bool(candidates),bool(pmids)]+=1
        if pmids:articles[k]=pmids
    Path("candidates.json").write_text(json.dumps(articles,sort_keys=True))
    print("posted candidate pmid trial_count")
    for k,n in sorted(counts.items()):print(*k,n)

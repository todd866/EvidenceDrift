from pathlib import Path
from urllib.request import urlopen
from urllib.parse import urlencode
import time,json,hashlib
Q="AREA[StudyType]INTERVENTIONAL AND AREA[OverallStatus]COMPLETED AND AREA[DesignAllocation]RANDOMIZED AND AREA[PrimaryCompletionDate]RANGE[01/01/2018, 12/31/2022]"
fields="NCTId,HasResults,PrimaryCompletionDate,StartDate,StudyFirstSubmitDate,StudyFirstPostDate,ResultsFirstPostDate,LeadSponsorClass,DesignModule,OverallStatus"
def fetch():
    cache=Path("frame1")
    cache.mkdir(exist_ok=True)
    token=None
    rows={}
    totals=set()
    for i in range(150):
        params={"query.term":Q,"countTotal":"true","pageSize":1000,"fields":fields}
        if token:params["pageToken"]=token
        url="https://clinicaltrials.gov/api/v2/studies?"+urlencode(params)
        path=cache/f"{i:03}.json"
        if not path.exists():
            for attempt in range(5):
                try:
                    time.sleep(1+attempt*3)
                    with urlopen(url,timeout=80) as f: data=f.read()
                    assert json.loads(data)["studies"]
                    path.write_bytes(data)
                    break
                except Exception as e:
                    if getattr(e,"code",0)==400:print(e.read()[:250]);raise
                    if attempt==4:raise
        data=json.loads(path.read_bytes())
        if "totalCount" in data: totals.add(data["totalCount"])
        for item in data["studies"]:
            p=item["protocolSection"]
            k=p["identificationModule"]["nctId"]
            assert k not in rows
            assert p["statusModule"]["overallStatus"]=="COMPLETED"
            assert p["designModule"]["designInfo"]["allocation"]=="RANDOMIZED"
            assert p["designModule"]["studyType"]=="INTERVENTIONAL"
            rows[k]=item
        token=data.get("nextPageToken")
        print(i,len(rows),totals,flush=True)
        if not token:break
    assert totals=={len(rows)} and not token
    return rows
if __name__=="__main__":
    rows=fetch()
    sample={}
    for year in range(2018,2023):
        ids=[k for k,v in rows.items() if v["protocolSection"]["statusModule"]["primaryCompletionDateStruct"]["date"][:4]==str(year) and v["protocolSection"]["designModule"]["designInfo"].get("primaryPurpose")=="TREATMENT"]
        sample[year]=sorted(ids,key=lambda k:hashlib.sha256(("sheettrace-validity-v1/"+k).encode()).digest())[:200]
        assert len(sample[year])==200
    Path("sample.json").write_text(json.dumps(sample,sort_keys=True))

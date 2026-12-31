"""Fetch public trial document metadata independently of result and reference status."""
from pathlib import Path
from urllib.request import urlopen
from urllib.parse import urlencode
import json,hashlib,time
from collections import Counter
from visibility import compare

def fetch(ids):
    root=Path("document_meta")
    root.mkdir(exist_ok=True)
    for i in range(0,len(ids),40):
        group=ids[i:i+40]
        query=urlencode({"query.id":" OR ".join(group),"fields":"NCTId,LargeDocumentModule,PrimaryCompletionDate,StartDate,StudyFirstPostDate","pageSize":50})
        f=root/(hashlib.sha256(query.encode()).hexdigest()+".json")
        if not f.exists():
            for j in range(5):
                try:
                    time.sleep(1+j*5)
                    with urlopen("https://clinicaltrials.gov/api/v2/studies?"+query,timeout=45) as r:content=r.read()
                    assert len(json.loads(content)["studies"])==len(group)
                    f.write_bytes(content)
                    break
                except Exception as e:
                    if getattr(e,"code",0)==400:print(e.read()[:240]);raise
                    if j==4:raise
        data=json.loads(f.read_bytes())["studies"]
        assert sorted(x["protocolSection"]["identificationModule"]["nctId"] for x in data)==sorted(group)
        yield from data
def main():
    f=Path("sample.json")
    assert hashlib.sha256(f.read_bytes()).hexdigest()=="e613195afc1f437b501d747120712bf43300a5336c00ad96df34e71e4c8cb490"
    ids=sum(json.loads(f.read_bytes()).values(),[])
    docs={}
    for i,x in enumerate(fetch(ids)):
        p=x["protocolSection"]
        k=p["identificationModule"]["nctId"]
        s=p["statusModule"]
        start=s.get("startDateStruct",{}).get("date")
        end=s["primaryCompletionDateStruct"]["date"]
        rows=[]
        for d in x.get("documentSection",{}).get("largeDocumentModule",{}).get("largeDocs",[]):
            if not (d.get("hasProtocol") or d.get("hasSap")):continue
            rows.append(dict(d,dated_start=compare(d.get("date"),start),dated_end=compare(d.get("date"),end),
                             upload_start=compare(d.get("uploadDate","")[:10],start),upload_end=compare(d.get("uploadDate","")[:10],end)))
        docs[k]=rows
        if (i+1)%40==0:print(i+1,flush=True)
    assert len(docs)==1000
    Path("docs.json").write_text(json.dumps(docs,sort_keys=True))
    for key in ("hasProtocol","hasSap","either"):
        groups=[[d for d in ds if key=="either" or d.get(key)] for ds in docs.values()]
        print(key,sum(map(bool,groups)),*[sum(any(x[k]=="before" for x in ds) for ds in groups) for k in ("dated_start","upload_start","dated_end","upload_end")])
if __name__=="__main__":main()

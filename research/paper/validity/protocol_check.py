"""Link all accessible early file uploads to the frozen frame. Counts are by trial."""
from pathlib import Path
from urllib.request import urlopen
import hashlib,json,re,time
from collections import Counter
def read(p):return json.loads(Path(p).read_bytes())
docs=read("docs.json")
strict=read("literal.json")
annual=read("sample.json")
assert sorted(docs)==sorted(sum(annual.values(),[]))
early={k:[d for d in ds if d["upload_end"]=="before"] for k,ds in docs.items()}
def counts():
    posted={x["protocolSection"]["identificationModule"]["nctId"]:x["hasResults"] for f in Path("frame1").glob("*.json") for x in read(f)["studies"]}
    print("file_type trials with_date_before_start uploaded_before_start with_date_before_primary_end uploaded_before_primary_end")
    for flag in ("hasProtocol","hasSap","either"):
        data=[[d for d in v if flag=="either" or d[flag]] for v in docs.values()]
        print(flag,sum(map(bool,data)),*[sum(any(d[field]=="before" for d in group) for group in data) for field in ("dated_start","upload_start","dated_end","upload_end")])
    print("posted file_present early_upload trial_count")
    for flags,n in sorted(Counter((posted[k],bool(docs[k]),bool(early[k])) for k in docs).items()):print(*flags,n)
    for label,det in [("any",lambda k:bool(docs[k])),("early",lambda k:bool(early[k])),("strict_and_early",lambda k:k in strict and bool(early[k]))]:
        print(label,"by year",[(y,sum(map(det,ids))) for y,ids in annual.items()])
def obtain():
    import pymupdf
    folder=Path("early")
    folder.mkdir(exist_ok=True)
    manifest=[]
    for k,group in early.items():
        for d in group:
            file=d["filename"]
            assert re.fullmatch(r"[A-Za-z0-9_]+\.pdf",file)
            target=folder/(k+"-"+file)
            url=f"https://cdn.clinicaltrials.gov/large-docs/{k[-2:]}/{k}/{file}"
            if not target.exists():
                for a in range(4):
                    try:
                        time.sleep(1+3*a)
                        with urlopen(url,timeout=60) as f:b=f.read(35000000)
                        assert b.startswith(b"%PDF") and len(b)==d["size"]
                        target.write_bytes(b)
                        break
                    except Exception:
                        if a==3:raise
            content=target.read_bytes()
            assert len(content)==d["size"]
            with pymupdf.open(target) as pdf:
                pages=[p.get_text() for p in pdf]
            target.with_suffix(".json").write_text(json.dumps(pages))
            print(k,file,len(pages),sum(map(len,pages)),flush=True)
            manifest.append([k,url,d["date"],d["uploadDate"],hashlib.sha256(content).hexdigest()])
    Path("early_manifest.json").write_text(json.dumps(manifest,indent=2))
if __name__=="__main__":
    import sys
    if "--obtain" in sys.argv:obtain()
    else:counts()

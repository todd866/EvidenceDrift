"""Trace discordant routes in the nine additional records. No inference from title alone."""
import json
from pathlib import Path
from urllib.request import urlopen
from xml.etree import ElementTree as E
def source(k):
    f=Path("reverse",k+".json")
    if not f.exists():
        with urlopen("https://clinicaltrials.gov/api/v2/studies/"+k,timeout=45) as r:
            raw=r.read()
        assert json.loads(raw)["protocolSection"]["identificationModule"]["nctId"]==k
        f.write_bytes(raw)
    return json.loads(f.read_bytes())
def check():
    articles=json.loads(Path("reverse.json").read_bytes())
    refs={p["protocolSection"]["identificationModule"]["nctId"]:p["protocolSection"].get("referencesModule",{}).get("references",[]) for f in Path("linked").glob("*.json") for p in json.loads(f.read_bytes())["studies"]}
    added=json.loads(Path("extras.json").read_bytes())
    assert len(added)==9
    for k,ids in added.items():
        for pid in ids:
            a=articles[pid]
            assert k in a["links"]["abstract"] and "Randomized Controlled Trial" in a["tags"]
            print(k,pid,[x["type"] for x in refs[k] if x.get("pmid")==pid],a["si"][:100] or "absent")
    a=articles["34476645"]
    assert "NCT01861054" in a["si"] and "NCT02370238" not in a["si"]
    assert "NCT02370238" in a["abstract"] and "NCT01861054" in a["abstract"]
    x=source("NCT02370238")
    y=source("NCT01861054")
    for trial in (x,y):
        p=trial["protocolSection"]
        print(p["identificationModule"]["nctId"],p["statusModule"]["studyFirstPostDateStruct"]["date"],p["designModule"]["enrollmentInfo"],p["identificationModule"]["briefTitle"])
    f=x["resultsSection"]["participantFlowModule"]
    assert "194 enrolled patients, 123 were randomized" in f["recruitmentDetails"]
    assert [int(o["numSubjects"]) for o in f["periods"][0]["milestones"][0]["achievements"]]==[62,61]
    assert "123 subjects were randomized" in a["abstract"]
    print("randomised arm sizes corroborated",62,61)
if __name__=="__main__":check()

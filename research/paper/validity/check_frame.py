"""Independent cross-tab and exploratory standardisation on overlapping strata."""
import json,hashlib
from collections import Counter,defaultdict
from pathlib import Path
import datetime as dt
def run():
    d={}
    ids=set()
    strata=defaultdict(Counter)
    coverage=Counter()
    for f in sorted(Path("frame1").glob("*.json")):
        for x in json.loads(f.read_bytes())["studies"]:
            p=x["protocolSection"]
            k=p["identificationModule"]["nctId"]
            assert k not in ids
            ids.add(k)
            s=p["statusModule"]
            year=int(s["primaryCompletionDateStruct"]["date"][:4])
            m=p["designModule"]
            treatment=m["designInfo"].get("primaryPurpose")=="TREATMENT"
            y=x["hasResults"]
            assert type(y)==bool
            coverage["all",y]+=1
            if treatment:coverage["treatment",y]+=1
            en=m.get("enrollmentInfo",{})
            n=en.get("count",0)
            if en.get("type")!="ACTUAL" or n<=0:continue
            if n<=10000:coverage["enrolment_up_to_10000",y]+=n
            start=s.get("startDateStruct",{}).get("date","")
            if not treatment or len(start)!=10:continue
            delta=(dt.date.fromisoformat(s["studyFirstSubmitDate"])-dt.date.fromisoformat(start)).days
            if delta==0:continue
            z=(year,p["sponsorCollaboratorsModule"]["leadSponsor"]["class"],tuple(sorted(m.get("phases",[]))),sum(n>=a for a in (50,100,500,1000)))
            strata[z][delta>0,y]+=1
    assert len(ids)==50792
    print("counts",sorted(coverage.items()))
    samples=[[0,0],[0,0]]
    num=[0,0]
    shared=0
    for z,c in strata.items():
        total=[c[j,0]+c[j,1] for j in (0,1)]
        if min(total)<5:continue
        shared+=1
        for j in (0,1):
            num[j]+=sum(total)*c[j,1]/total[j]
            samples[j][0]+=total[j]
            samples[j][1]+=c[j,1]
    print("shared strata",shared,"before and after n, posted",samples,"standardised rates",[v/sum(s[0] for s in samples) for v in num])
    print("sample digest",hashlib.sha256(Path("sample.json").read_bytes()).hexdigest())
if __name__=="__main__":run()

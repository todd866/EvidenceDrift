"""Date intervals preserve month precision. No result on registry does not imply no paper."""
import json,calendar,hashlib
from pathlib import Path
from collections import Counter,defaultdict
from registry import fetch
def interval(s):
    if not s:return None
    z=list(map(int,s.split("-")))
    if len(z)==1:return (z[0],1,1),(z[0],12,31)
    if len(z)==2:return (*z,1),(*z,calendar.monthrange(*z)[1])
    return tuple(z),tuple(z)

def compare(a,b):
    a,b=interval(a),interval(b)
    if not a or not b:return "unknown"
    if a[1]<b[0]:return "before"
    if a[0]>b[1]:return "after"
    if a[0]==a[1]==b[0]==b[1]:return "same"
    return "overlap"

def tabulate(rows):
    counts=defaultdict(Counter)
    for item in rows.values():
        p=item["protocolSection"]
        s=p["statusModule"]
        d=p["designModule"]
        e=d.get("enrollmentInfo",{})
        yr=s["primaryCompletionDateStruct"]["date"][:4]
        assert 2018<=int(yr)<=2022
        purpose=d["designInfo"].get("primaryPurpose","UNKNOWN")
        sponsor=p["sponsorCollaboratorsModule"]["leadSponsor"]["class"]
        phase="+".join(d.get("phases",[])) or "UNKNOWN"
        start=s.get("startDateStruct",{}).get("date")
        sub=compare(s.get("studyFirstSubmitDate"),start)
        pub=compare(s.get("studyFirstPostDateStruct",{}).get("date"),start)
        n=e.get("count",0) if e.get("type")=="ACTUAL" else 0
        results=int(item["hasResults"])
        for scope in (["all","therapy"] if purpose=="TREATMENT" else ["all"]):
            for k in ["total",yr,"purpose_"+purpose,"sponsor_"+sponsor,"phase_"+phase,"submit_"+sub]:
                c=counts[scope,k]
                c.update({"n":1,"r":results,"actual":int(n>0),"enrol":n,"visible":n*results,"s_"+sub:1,"p_"+pub:1,"missing_date":int(results and "resultsFirstPostDateStruct" not in s)})
    print("scope stratum n results actual enrol visible s_before s_same s_after s_overlap s_unknown p_before p_same p_after p_overlap p_unknown missing_date")
    for (scope,k),c in sorted(counts.items()):
        print(scope,k,*(c[a] for a in "n r actual enrol visible s_before s_same s_after s_overlap s_unknown p_before p_same p_after p_overlap p_unknown missing_date".split()))
if __name__=="__main__":
    assert compare("2020-02-29","2020-02")=="overlap"
    assert compare("2020-02","2020-03-01")=="before"
    assert compare(None,"2020")=="unknown"
    assert compare("2020-01-02","2020-01-02")=="same"
    tabulate(fetch())

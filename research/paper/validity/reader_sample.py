"""Freeze a masked second reading. Load only identifiers, registry fields and papers."""
import json,hashlib
from pathlib import Path
read=lambda p:json.loads(Path(p).read_bytes())
def frame():
    tasks=[(k,p) for k,ids in read('literal.json').items() for p in ids]
    queue=sorted(tasks,key=lambda v:hashlib.sha256(str(v).encode()).digest())
    assert len(queue)==382
    prior={"NCT03435445","NCT03719352","NCT04120337","NCT04263493","NCT05162924","NCT02655016","NCT02815319","NCT03745651","NCT04006925","NCT03283982","NCT04715698","NCT04170686","NCT02597933","NCT02811614","NCT03445286"}
    cut=set()
    sample=[]
    for k,p in sorted(queue[:100],key=lambda v:hashlib.sha256(("blind-second-v1/"+str(v)).encode()).hexdigest()):
        if k in prior or k in cut:continue
        cut.add(k)
        sample.append((k,p))
        if len(sample)==20:break
    assert len(sample)==20
    return sample
if __name__=="__main__":
    trials={p["protocolSection"]["identificationModule"]["nctId"]:p["protocolSection"] for f in Path("linked").glob("*.json") for p in read(f)["studies"]}
    papers=read("papers.json")
    for i,(k,p) in enumerate(frame(),1):
        trial=trials[k]
        outcome=trial["outcomesModule"]["primaryOutcomes"][0]
        print(json.dumps([i,k,p,trial["identificationModule"]["briefTitle"],outcome,papers[p]["title"],papers[p]["abstract"]]))

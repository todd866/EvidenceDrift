"""Descriptive reconstruction of factorial randomised contrasts, no adherence filter."""
from pathlib import Path
import csv,math,hashlib
from collections import Counter

def estimate(group,f):
    v=Counter(f(x) for x in group)
    return v[True],v[True]+v[False]

def audit(rows,key):
    arms=[[x for x in rows if (x[key]!="N")==treated] for treated in (True,False)]
    print(key,*map(len,arms))
    for name,f in [
        ("death14",lambda x:x["ID14"]=="1"),
        ("death_dependence",lambda x:x["OCCODE"] in ("1","2") if x["OCCODE"] in ("1","2","3","4") else None),
        ("ischaemic",lambda x:x["ISC14"]=="1"),
        ("ischaemic_or_unknown",lambda x:"1" in (x["ISC14"],x["NK14"])),
        ("haemorrhagic",lambda x:x["H14"]=="1"),
        ("death_or_recurrence",lambda x:"1" in (x["ID14"],x["STRK14"]))]:
        (a,n),(b,m)=[estimate(g,f) for g in arms]
        p,q=a/n,b/m
        se=math.sqrt(p*(1-p)/n+q*(1-q)/m)
        print(f"{name} {a}/{n} {b}/{m} {p:.1%} {q:.1%} RD/1000 {1000*(p-q):.2f} [{1000*(p-q-1.96*se):.2f}, {1000*(p-q+1.96*se):.2f}]")
        if name=="death_dependence":
            N,M=map(len,arms)
            print("all missing assignments RD/1000 bounds",round(1000*(a/N-(b+M-m)/M),2),round(1000*((a+N-n)/N-b/M),2))
if __name__=="__main__":
    assert hashlib.sha256(Path("IST.rda").read_bytes()).hexdigest()=="e32ecb5aeedd18a41584e855e1d25fff358577880856ad9fd15048ef89978116"
    with open("ist.csv") as f: rows=list(csv.DictReader(f))
    assert len(rows)==19435
    assert set(x["RXHEP"] for x in rows)==set("NLMH") and set(x["RXASP"] for x in rows)==set("YN")
    for k in "ID14 ISC14 NK14 STRK14 H14 SET14D".split():
        assert {x[k] for x in rows}=={"0","1"}
    for k in ("RXASP","RXHEP"):
        assert Counter(x[k]!="N" for x in rows if x["SET14D"]=="0")=={True:1,False:1}
        audit(rows,k)

"""Finite-population estimates for the 29,005 treatment records. Units are trials."""
from pathlib import Path
import json,math
from collections import Counter,defaultdict
def load(name):return json.loads(Path(name).read_bytes())

def estimate(strata,pop):
    # Simple random sampling without replacement within year, treating hash as random.
    total=sum(pop.values())
    mu=var=0
    for yr,N in pop.items():
        v=strata[yr]
        n=len(v)
        assert n==200 and N>=n
        m=sum(v)/n
        s2=sum((x-m)**2 for x in v)/(n-1)
        mu+=N*m/total
        var+=(N/total)**2*(1-n/N)*s2/n
    return [round(100*v,2) for v in (mu,mu-1.96*math.sqrt(var),mu+1.96*math.sqrt(var))]

def analysis():
    trials=load("sample.json")
    snapshot={}
    pop=Counter()
    for f in Path("frame1").glob("*.json"):
        for x in load(f)["studies"]:
            p=x["protocolSection"]
            if p["designModule"]["designInfo"].get("primaryPurpose")=="TREATMENT":
                k=p["identificationModule"]["nctId"]
                year=p["statusModule"]["primaryCompletionDateStruct"]["date"][:4]
                pop[year]+=1
                snapshot[k]=(year,x["hasResults"])
    assert sum(pop.values())==len(snapshot)==29005
    refs=load("candidates.json")
    forward=load("literal.json")
    reverse=load("reverse.json")
    new=defaultdict(set)
    strict=defaultdict(set)
    for pmid,a in reverse.items():
        for k in set().union(*a["links"].values()):
            new[k].add(pmid)
            if k in a["links"]["abstract"] and "Randomized Controlled Trial" in a["tags"]:
                strict[k].add(pmid)
    print("year sizes",dict(sorted(pop.items())))
    print("reverse retrieved, linked citations",len(reverse),len(set().union(*new.values())))
    values=defaultdict(lambda:defaultdict(list))
    overlap=Counter()
    extra={}
    for year,ids in trials.items():
        for k in ids:
            assert snapshot[k][0]==year
            posted=snapshot[k][1]
            direct=bool(strict[k])
            known=k in forward
            found=known or direct
            overlap[posted,known,direct]+=1
            if direct and not known:extra[k]=sorted(strict[k])
            metrics=dict(registry=posted,any_registry_pmid=k in refs,any_reverse_id=bool(new[k]),forward=known,reverse=direct,either_strict=found,
                        strict_gain=direct and not known,registry_or_strict=posted or found,
                        unposted_strict=not posted and found,neither=not posted and not found)
            for label,x in metrics.items():values[label][year].append(int(x))
    for flags,n in sorted(overlap.items()):print("posted forward reverse",*flags,n)
    for label,series in values.items():
        print(label,sum(sum(x) for x in series.values()),*estimate(series,pop))
    print("forward strict pairs absent from reverse",sum(len(set(v)-strict[k]) for k,v in forward.items()))
    Path("extras.json").write_text(json.dumps(extra,sort_keys=True))
if __name__=="__main__":analysis()

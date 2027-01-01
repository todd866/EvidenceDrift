"""Aggregate reference frequencies and conditional occupational reweighting."""
import json
import sys
from fractions import Fraction as Q
from hashlib import sha256
from pathlib import Path
from xml.etree import ElementTree

GROUPS = dict(EAS="CDX CHB CHS JPT KHV", AFR="ACB ASW ESN GWD LWK MSL YRI",
              AMR="CLM MXL PEL PUR", EUR="CEU FIN GBR IBS TSI",
              SAS="BEB GIH ITU PJL STU")


def panel(data):
    assert data["name"]=="rs66930627"
    assert any(m["location"]=="1:161704797-161704797" and m["assembly_name"]=="GRCh38"
               and m["strand"]==1 for m in data["mappings"])
    rows = sorted((x["population"].split(":")[-1],x["allele"],x["allele_count"])
                  for x in data["populations"] if x["population"].startswith("1000GENOMES:phase_3:"))
    assert sha256(json.dumps(rows).encode()).hexdigest()=="c113f18de7dc5e295fcfed4be61885652e4f09f7b68e6d7c3d4593a743f63941"
    a = {(code,allele):count for code,allele,count in rows}
    groups = {k:v.split() for k,v in GROUPS.items()}
    for key,codes in list(groups.items())+[("ALL",list(groups))]:
        for allele in "CT":
            assert sum(a[c,allele] for c in codes)==a[key,allele]
    return {k:(a[k,"C"],a[k,"C"]+a[k,"T"]) for k in sorted({i for i,j in a})}


def totals(n):
    return [k for k in range(2*n+1) if 65*2*n <= 200*k < 67*2*n]


def feasible(n,d,cap=Q(1)):
    for k in totals(n):
        for x in range(max(0,k-2*(n-d)),min(k,2*d)+1):
            p,q = Q(x,2*d),Q(k-x,2*(n-d))
            if abs(p-q)<=cap:
                yield p,q


def weighted(p,q,f):
    return f*p+(1-f)*q


def fmt(values):
    return " ".join(f"{100*float(v):.2f}" for v in values)


def main(root):
    doc = ElementTree.parse(root/"jej.xml")
    text = " ".join("".join(p.itertext()) for p in doc.iter("p"))
    assert "33% in Jeju and 7% in mainland Korea" in text
    assert "two from Jeju" in text
    src = (root/"generateFrq.sh").read_text()
    assert all(t in src for t in ("JEU/JEJ","HAE/JEJ","--freq","--within"))
    result = panel(json.loads((root/"var").read_text()))
    print("Phase 3 C count, denominator, percent")
    for code,(x,n) in result.items():
        print(code,x,n,fmt([Q(x,n)]))
    print("Conditional n, rounded totals, diver count, nondiver min/max, 10% workforce min/max")
    for n,ds in [(51,range(20,28)),(57,[27])]:
        for d in ds:
            pairs = list(feasible(n,d))
            q = [b for a,b in pairs]
            p = [weighted(a,b,Q(1,10)) for a,b in pairs]
            print(n,totals(n),d,fmt([min(q),max(q),min(p),max(p)]))
    print("n=51 gap cap, min/max nondivers, min/max reweighted, allocations")
    for cap in [5,10,20,50,100]:
        pairs = [p for d in range(20,28) for p in feasible(51,d,Q(cap,100))]
        q = [b for a,b in pairs]
        p = [weighted(a,b,Q(1,10)) for a,b in pairs]
        print(cap,fmt([min(q),max(q),min(p),max(p)]),len(pairs))
    print("Minimum occupational gap if nondivers at most 10%")
    print(fmt([min(a-b for d in range(20,28) for a,b in feasible(51,d) if b<=Q(1,10))]))


if __name__=="__main__":
    main(Path(sys.argv[1]))

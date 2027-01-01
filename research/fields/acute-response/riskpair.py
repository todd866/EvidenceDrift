from pathlib import Path
from urllib.request import urlopen
from xml.etree import ElementTree as ET
from hashlib import sha256
from itertools import combinations
from collections import Counter
import sys
import re

sources = {
    "mirtazapine": ("4158430","9d00291b931bc27dbc422f88daf3ec52bb729c5706a28eea50f38cf79ac3c4b7"),
    "sertraline": ("4163971","9b23b2564c54f197dcc63fd09b545aede2c54b81f73b9d0c7ceaea7b6cbdbaa2"),
    "escitalopram": ("4164382","80e84d1b5985efb0e456ebce686d653ae8fdd788b521323ef9cc1768ad7d954e"),
    "milnacipran": ("4164845","6b41ef49284db157360233044432f73282f3f5d091c555551854684330dadc11"),
    "duloxetine": ("4169791","45d4b3581d0969d504fe501ee5f08660f6a85543dbe23be7f16ffdefc4c39c33"),
    "fluvoxamine": ("4171125","55e9257f20d9a6ad73716c85c5203212ec3d94e770b6162bab5f0ccbcd487d2a"),
    "citalopram": ("4204633","01d9df60b0150d3909ae7621a1a56ae6636de7b8726972d9753a30809cc3b061"),
}
from collections import defaultdict

domains = ["sequence generation","allocation concealment","blinding",
           "incomplete outcome data","selective reporting"]
codes = {"Low risk":"L","Unclear risk":"U","High risk":"H","Yes":"L","No":"H","Unclear":"U"}

def flat(t):
    return " ".join("".join(t.itertext()).split())

groups = defaultdict(list)
reasons = Counter()
for drug,(pmc,digest) in sources.items():
    name = f"PMC{pmc}.1"
    url = f"https://pmc-oa-opendata.s3.amazonaws.com/{name}/{name}.xml"
    raw = (Path(sys.argv[1])/name).read_bytes() if sys.argv[1:] else urlopen(url,timeout=45).read()
    assert sha256(raw).hexdigest()==digest
    root = ET.fromstring(raw)
    sec = next(s for s in root.iter("sec") if flat(s).startswith("Characteristics of included studies"))
    label = None
    profile = []
    for p in sec.findall("p"):
        ref = p.find("xref")
        if ref is None:
            ref = p.find("bold/xref")
        if ref is not None:
            label = flat(ref)
        t = p.find("table-wrap")
        if t is None:
            continue
        assert label and t.get("id")
        vals = {}
        for row in t.iter("tr"):
            if len(row)!=3:
                continue
            heading = flat(row[0]).lower()
            for domain in domains:
                if domain in heading:
                    assert domain not in vals
                    if flat(row[1]) == "YesUnclear":
                        print("ambiguous",drug,label,domain)
                        continue
                    vals[domain] = codes[flat(row[1])]
                    if domain=="selective reporting" and "protocol is not available but it is clear" in flat(row[2]).lower():
                        reasons[drug,vals[domain]] += 1
        vector = "".join(vals.get(k,"-") for k in domains)
        assert len(vals)>=3, (label,vector)
        key = re.sub(r" (\d{4}) \([^)]+\)$",r" \1",label)
        groups[key].append((drug,t.get("id"),vector))
        profile.append(vector)
        label = None
    print(drug,len(profile),"reporting",dict(Counter(v[4] for v in profile)))

print("unavailable protocol rationale",reasons)
assert reasons=={("sertraline","L"):22,("milnacipran","L"):4}
pairs = []
other = []
for label,group in sorted(groups.items()):
    for (a,i,x),(b,j,y) in combinations(group,2):
        if a==b:
            continue
        print(label,a,i,x,b,j,y,sep="\t")
        pairs.append([u+v for u,v in zip(x,y)])
        if "fluvoxamine" not in (a,b):
            other.append(pairs[-1])
print("tables",sum(map(len,groups.values())),"pairs",len(pairs))
for domain,col in zip(domains,zip(*pairs)):
    valid = [r for r in col if "-" not in r]
    print(domain,len(valid),sum(a!=b for a,b in valid),sum(set(r)==set("HL") for r in valid))
for rows in (pairs,[r for r in pairs if all("-" not in k for k in r)],other):
    print(len(rows),"any difference",sum(any(a!=b and "-" not in a+b for a,b in r) for r in rows),
          "any opposite",sum(any(set(k)==set("HL") for k in r) for r in rows),
          "high risk exclusion changes",sum(("H" in x)!=("H" in y) for x,y in map(lambda r:list(zip(*r)),rows)))

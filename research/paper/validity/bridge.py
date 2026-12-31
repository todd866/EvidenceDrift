"""Strict text/metadata proxy, never a classification of missing primary results."""
from pathlib import Path
from collections import Counter
import json,re
read=lambda f:json.loads(Path(f).read_bytes())
posted={x["protocolSection"]["identificationModule"]["nctId"]:x["hasResults"] for p in Path("frame1").glob("*.json") for x in read(p)["studies"]}
links=read("candidates.json")
papers=read("papers.json")
sample=read("sample.json")
counts=Counter()
eligible={}
for year,ids in sample.items():
    for k in ids:
        matches=[]
        for pmid in links.get(k,[]):
            if pmid not in papers:continue
            v=papers[pmid]
            if re.search(r"(?<![A-Z0-9])"+k+r"(?![A-Z0-9])",v["abstract"].upper()) and "Randomized Controlled Trial" in v["tags"]:
                matches.append(pmid)
        counts[posted[k],k in links,bool(matches)]+=1
        if matches:eligible[k]=matches
assert sum(counts.values())==1000
print("posted pmid literal_and_indexed trials")
for k,n in sorted(counts.items()):print(*k,n)
Path("literal.json").write_text(json.dumps(eligible,sort_keys=True))

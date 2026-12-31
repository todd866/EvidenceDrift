"""Account for every matching edge. Reuses the locked reports.py classifier."""
from itertools import product
from pathlib import Path
from collections import Counter
import sys,json,re
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/"followed"/"blind"))
from reports import classify

eligible={p.name for p in Path("body").iterdir() if re.search("heart failure|HFrEF|cardiomyopathy",p.read_text(),re.I) and re.search("guideline|GDMT",p.read_text(),re.I)}
assert len(eligible)==403 and eligible=={p.name for p in Path("extract").iterdir()}
groups={"poor":[],"recovery":[]}
counts=Counter()
for k in sorted(eligible):
    x=json.loads(Path("extract",k).read_bytes())
    label=classify(x,Path("body",k).read_text())
    counts[label]+=1
    if label in groups:groups[label].append((k,x))
print("filter counts",sorted(counts.items()))
pairs=list(product(*groups.values()))
print("possible",len(pairs))
for key in ("setting","sex","etiology","age","ef","months","sglt","mra"):
    gap={"age":10,"ef":5,"months":3}.get(key)
    pairs=[((i,x),(j,y)) for (i,x),(j,y) in pairs if
           (abs(x[key]-y[key])<=gap if gap else x[key]==y[key])]
    print(key,len(pairs))
    if key=="months":assert [(i,j) for (i,x),(j,y) in pairs]==[("41018405","42359423")]
assert not pairs
for k,phrase in [("41018405","allowing for the addition of empagliflozin"),("42359423","empagliflozin 10 mg daily was initiated")]:
    assert phrase in Path("body",k).read_text()

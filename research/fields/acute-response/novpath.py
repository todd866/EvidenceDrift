"""Integer feasibility of observed histories, Novick et al. Figure 1 and Results."""
from hashlib import sha256
from itertools import product
from pathlib import Path
import sys
from urllib.request import urlopen
from xml.etree import ElementTree as ET

import numpy as np
from scipy.optimize import Bounds, LinearConstraint, milp

def source(i, name, digest):
    base = "https://pmc-oa-opendata.s3.amazonaws.com/PMC5673035.1/"
    raw = Path(sys.argv[i]).read_bytes() if sys.argv[1:] else urlopen(base+name, timeout=45).read()
    if sha256(raw).hexdigest() != digest:
        raise ValueError("Recheck source version")
    return raw

xml = source(1, "PMC5673035.1.xml", "8f03b706db6b754cf7415fa0c0c0c90da32a6b1c9064053b0e62373c21e2428e")
source(2, "ppa-11-1859Fig1.jpg", "19be6721ca508afc0a82aeac7db860e1df1db1c71479f958e76b17ceccbfdd18")
text = "".join(ET.fromstring(xml).itertext())
for phrase in ("916 patients", "719 patients", "n=668", "n=614", "1,297", "1,018"):
    assert phrase in text

# Manual transcription. Rows are weeks 8/16/24, columns no/yes/missing, tenths of %.
fig = [[[509,392,99],[272,529,199],[148,587,265]],
       [[699,195,106],[422,377,201],[258,479,264]],
       [[733,159,108],[452,342,207],[284,449,267]]]
N = 1297
# 2 denotes missing. No imputation of unobserved statuses.
states = [(c,f,2 if 2 in (c,f) else c*f) for c,f in product(range(3),repeat=2)]
h = np.array(list(product(states,repeat=3)))
c,f,r = h.transpose(2,0,1)
rows, lo, hi = [], [], []
def add(ind, lower, upper=None):
    rows.append(ind)
    lo.append(lower)
    hi.append(lower if upper is None else upper)

add(np.ones(len(h)),N)
for j, field in enumerate((c,f,r)):
    for w in range(3):
        for status, p in enumerate(fig[j][w]):
            add(field[:,w]==status, ((2*p-1)*N+1999)//2000, ((2*p+1)*N)//2000)
for v, total in zip((c,f,r),(916,719,668)):
    add((v==1).any(axis=1),total)
add((c!=2).any(axis=1),N)
table2_index = len(rows)
add((r!=2).any(axis=1),668+614)
for w, assessed in enumerate([1172,1128,1018]):
    add((c[:,w]!=2)|(f[:,w]!=2),0,assessed)

def limits(target):
    a = np.array(rows,dtype=int)
    vals = []
    for sign in [1,-1]:
        result = milp(sign*target.astype(float),integrality=1,bounds=Bounds(0,N),
                      constraints=LinearConstraint(a,lo,hi),options={"mip_rel_gap":0})
        if not result.success:
            raise ValueError(result.message)
        x = np.rint(result.x).astype(int)
        assert min(x)>=0 and np.all(a@x>=lo) and np.all(a@x<=hi)
        vals.append(int(x@target))
    return vals

y = r==1
for w in range(3):
    for label, ind in [("joint",y),("symptoms only",(c==1)&(f==0)),
                       ("function only",(c==0)&(f==1)),("discordant",c!=f)]:
        print(w,label,limits(ind[:,w] & (r[:,w]!=2)))
for label, mask in [
    ("all three",y.all(axis=1)), ("exactly once",y.sum(axis=1)==1),
    ("adjacent",y[:,1] & (y[:,0]|y[:,2])),
    ("last two",y[:,1]&y[:,2]), ("first and last",y[:,0]&y[:,2]),
    ("earlier yes, final no",y[:,:2].any(axis=1)&(r[:,2]==0)),
    ("earlier yes, final missing",y[:,:2].any(axis=1)&(r[:,2]==2)),
    ("symptom only at 8, both at 24",(c[:,0]==1)&(f[:,0]==0)&y[:,2]),
    ("ever discordant",((c!=f)&(r!=2)).any(axis=1))]:
    print(label,limits(mask))

# Sensitivity to interpreting the 15 absent from Table 2 as unclassified.
rows.pop(table2_index)
lo.pop(table2_index)
hi.pop(table2_index)
print("without Table 2 observed-status constraint")
for mask in [y.all(axis=1), y[:,1]&y[:,2], ((c!=f)&(r!=2)).any(axis=1),
             (c[:,0]==1)&(f[:,0]==0)&y[:,2]]:
    print(limits(mask))

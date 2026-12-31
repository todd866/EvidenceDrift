"""Driessen et al., publisher JATS Tables 1 and 2. No investigator records emitted."""
from collections import defaultdict
from math import comb
from fractions import Fraction
import hashlib
import sys
from pathlib import Path
from xml.etree import ElementTree as ET

raw = Path(sys.argv[1]).read_bytes()
if hashlib.sha256(raw).hexdigest() != "59ff780ea4609112668e4ee13cc6024b0bd978c4100dda1f1609a4eb7529ada3":
    raise ValueError("Review revised publisher file")
a,b = [[["".join(c.itertext()).strip() for c in tr] for tr in tab.iter("tr")]
       for tab in ET.fromstring(raw).iter("table")]
pub,unpub = defaultdict(list),defaultdict(list)
group = pub
started = [0,0]
for row in a:
    if "UNPUBLISHED" in row:
        group = unpub
    if row[0].isdigit():
        grant = int(row[0])
        if "*" not in row[2]:
            started[int(group is unpub)] += 1
    if all(x in ("0","1") for x in row[-4:]):
        group[grant].append(tuple(map(int,row[-4:])))
assert started == [42,13] and (len(pub),len(unpub)) == (42,9)
for group in (pub,unpub):
    ratings = sum(group.values(),[])
    print("rated grants, studies, criteria totals, all",len(group),len(ratings),
          list(map(sum,zip(*ratings))),sum(map(all,ratings)))

def fisher(n,x,m,y):
    # Probability-ordering two-sided Fisher test with fixed margins.
    def ways(k):
        return comb(m,k)*comb(n,x+y-k)
    return float(Fraction(sum(ways(k) for k in range(max(0,x+y-n),min(m,x+y)+1)
                              if ways(k)<=ways(y)),comb(n+m,x+y)))

u = sum(v[0][-1] for v in unpub.values())
for rule in ("study","any","all"):
    if rule == "study":
        counts = [r[-1] for rows in pub.values() for r in rows]
    else:
        counts = [(any if rule=="any" else all)(r[-1] for r in rows)
                  for rows in pub.values()]
    n,x = len(counts),sum(counts)
    for missing in (0,3,4):
        print(rule, x,n,u,9+missing,"two-sided p",round(fisher(n,x,9+missing,u),6))

for i in range(2,len(b),4):
    header,hidden,visible,combined = b[i:i+4]
    assert int(hidden[1])+int(visible[1]) == int(combined[1])
    print(header[0][:4],visible[2:4],combined[2:4],combined[10],header[12])

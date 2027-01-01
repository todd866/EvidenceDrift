"""Reconcile the 2018 comparison, Tables 1–2. Counts are public aggregates."""
from hashlib import sha256
from pathlib import Path
from urllib.request import urlopen
from xml.etree import ElementTree as ET
import sys

url = "https://pmc-oa-opendata.s3.amazonaws.com/PMC6165742.1/PMC6165742.1.xml"
raw = Path(sys.argv[1]).read_bytes() if sys.argv[1:] else urlopen(url, timeout=45).read()
assert sha256(raw).hexdigest() == "37dbed02ccf1834c6daf0a17fca9ac6e078433775cbcdb893dc532c1efe124de"
root = ET.fromstring(raw)
assert "n=985" in "".join(root.itertext())

def read(i):
    table = root.findall(".//table-wrap")[i]
    return [["".join(c.itertext()).strip() for c in row] for row in table.findall(".//tr")]

def num(cell):
    return int(cell.split()[0])

t1, t2 = read(0), read(1)
# Drug order differs across tables.
base = dict(zip(t1[0][1:6], map(num, t1[2][1:6])))
names = t2[0][1:6]
assert set(base) == set(names) and sum(base.values()) == 1246
results = {}
for section in ["Clinical remission", "Functional remission", "Recovery"]:
    start = next(i for i,row in enumerate(t2) if row and row[0] == section)
    block = t2[start+1:start+4]
    assert [row[0] for row in block] == ["No","Yes","Lost to follow-up"]
    assert all(sum(map(num,row[1:6])) == num(row[6]) for row in block)
    results[section] = dict(zip(names,zip(*[list(map(num,row[1:6])) for row in block])))

groups = []
for name in names:
    n = base[name]
    (cn,cy,cl),(fn,fy,fl),(rn,ry,rl) = [v[name] for v in results.values()]
    nc,nf,nr = cn+cy,fn+fy,rn+ry
    assert nc+cl == n and nf+fl == nr+rl <= n
    # Conditional on recovery evaluable iff both components evaluable.
    assert nr <= min(nc,nf) and nc+nf-nr <= n
    feasible = [(i,j) for i in range(max(0,cy-(nc-nr)-ry),cy-ry+1)
                for j in range(max(0,fy-(nf-nr)-ry),fy-ry+1)
                if i+j <= rn]
    print(name, n, nr+rl, nr, ry, "symptom-only range", min(i for i,j in feasible),
          max(i for i,j in feasible), "function-only range", min(j for i,j in feasible),
          max(j for i,j in feasible))
    groups.append((n,nr+rl,nr,ry))

assert names[0]=="Duloxetine"
d = groups[0]
s = tuple(map(sum,zip(*groups[1:])))
assert d == (555,546,415,300) and s == (691,673,503,272)
for k in range(3):
    print("denominator",d[k],s[k],"rates and gap",d[3]/d[k],s[3]/s[k],d[3]/d[k]-s[3]/s[k])

def needed(x):
    return ((300+x)*691+554)//555-272

assert all((300+x)*691 > (272+188)*555 for x in range(70,141))
for x in [0,35,69,70]:
    print("unobserved duloxetine successes, SSRI successes needed",x,needed(x))
print("full bounds",300/555-460/691,440/555-272/691)
# Illustration only. TESD rates manually taken from PMID 22121997.
for group, harm in [(d,.234),(s,.287)]:
    recovery = group[3]/group[2]
    print("hypothetical same population, recovery without TESD",
          max(0,recovery-harm),min(recovery,1-harm))
possible = [(needed(x)/188-x/140,x,needed(x)) for x in range(141) if needed(x)<=188]
print("minimum rate imbalance for catch-up", min(possible))

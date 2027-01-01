"""Check every subgroup Q in Tables 2 and 3 of PMC13507347.1."""
from hashlib import sha256
from pathlib import Path
import re
import sys
from urllib.request import urlopen
from xml.etree import ElementTree
from scipy.stats import chi2

url = "https://pmc-oa-opendata.s3.amazonaws.com/PMC13507347.1/PMC13507347.1.xml"
digest = "df31f3cd23cfa9f7e603f2bab88661a569b1791c3cb98d34c731d8d283a3a91a"
data = Path(sys.argv[1]).read_bytes() if len(sys.argv)>1 else urlopen(url, timeout=30).read()
assert sha256(data).hexdigest() == digest
tables = list(ElementTree.fromstring(data).iter("table-wrap"))
pattern = re.compile(r"Q\s*\((\d+)\)\s*=\s*(\d+\.\d+),\s*p\s*([=<])\s*(0\.\d+)")
counts = []
for index in (2,3):
    n = bad = flips = 0
    for row in tables[index-1].iter("tr"):
        line = " ".join(" ".join(c.itertext()) for c in row)
        if "Q" not in line:
            continue
        df, q, op, p = pattern.search(line).groups()
        assert len(q.split(".")[1]) == 2
        lower, upper = chi2.sf([float(q)+.005, float(q)-.005], int(df))
        half = .5 * 10**(-len(p.split(".")[1]))
        ok = (lower < float(p) if op == "<" else
              lower <= float(p)+half and upper >= float(p)-half)
        flip = (float(p) < .05 and lower > .05) or (
            op == "=" and float(p) > .05 and upper < .05)
        print(index, n+1, df, q, op+p, lower, upper, "compatible" if ok else "check", flip)
        n += 1
        bad += int(not ok)
        flips += int(flip)
    counts.append((n,bad,flips))
print(counts)
assert counts == [(9,3,1),(4,1,0)]

"""Reconstruct the published SMD. Model SEs cannot recover endpoint sample SDs."""
import hashlib, io
from contextlib import redirect_stdout
from math import sqrt
from urllib.request import urlopen
from xml.etree import ElementTree as ET
with redirect_stdout(io.StringIO()):
    from absence import g
url="https://pmc-oa-opendata.s3.amazonaws.com/PMC5282719.1/PMC5282719.1.xml"
with urlopen(url,timeout=30) as stream:
    raw=stream.read()
assert hashlib.sha256(raw).hexdigest()=="ea54bed29daa897d15e2b6a053951694ff344ede13d53f2657ad82924c196e08"
root=ET.fromstring(raw)
tab=list(root.iter("table-wrap"))[1]
assert "standard error" in "".join(tab.itertext())
rows=[["".join(c.itertext()).strip() for c in row] for row in tab.iter("tr")]
assert rows[2][:4]==["M (SE)"]*4
row,=[r for r in rows if r[0].startswith("MADRS")]
assert row[2:5:2]==["14.8 (1.1)","20.5 (1.2)"]
text=" ".join("".join(root.itertext()).split())
assert "32.3% (n = 10)" in text and "8.0% (n = 2)" in text
assert "a score less than 10 on the MADRS" in text
d,var=g(14.8,1.1,31,20.5,1.2,25)
ci=[round(x,2) for x in (d,d-1.96*sqrt(var),d+1.96*sqrt(var))]
print("SE in SD slots",ci)
assert ci==[-4.91,-5.99,-3.83]
for n,r,mean,sd in [(31,10,14.8,1.1),(25,2,20.5,1.2)]:
    # Ignore every non-remitter, round in the favourable direction.
    lower=r*(mean-.05-10)**2
    upper=(n-1)*(sd+.05)**2
    print(n,lower,upper,sqrt(lower/(n-1)))
    assert lower>upper

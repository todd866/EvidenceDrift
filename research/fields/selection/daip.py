"""Conditional consistency check for Tinland et al., Table 3, PMC9171654.1 XML."""
from fractions import Fraction as F
import hashlib
from pathlib import Path
import re
import sys
from xml.etree import ElementTree as ET

raw = Path(sys.argv[1]).read_bytes()
if hashlib.sha256(raw).hexdigest() != '852980d9eb1c1a4c47db75fc6b57d027bc26cb47cbf2013b46e66f276a4fa479':
    raise ValueError("version changed")
t = ET.fromstring(raw).find(".//table-wrap[@id='yoi220035t3']")
rows = [[''.join(c.itertext()) for c in r] for r in t.iter('tr')]
sizes = [int(re.search(r'n\s*=\s*(\d+)',c)[1]) for c in rows[1][:2]]
mandatory, admitted = [[int(x.split()[0]) for x in rows[j][1:3]] for j in [3,5]]
assert sizes == [196,198] and mandatory == [53,79] and admitted == [70,79]
print("compulsory RD",mandatory[0]/sizes[0]-mandatory[1]/sizes[1])
print("reported secondary values",rows[5][5],rows[6][2],rows[7][2])
n = admitted[1]
assert n == mandatory[1]
half = F(1,200)
mean = F(rows[6][2].split()[0])
m,sd = [F(x) for x in re.findall(r'\d+\.\d+', rows[7][2])]
cap = int((mean+half)*sizes[1])
# If all n admitted people had a compulsory admission then each person's
# noncompulsory fraction r is at most (k-1)/k for k total stays.
for k in range(1,cap+1):
    for v in range(k):
        r = F(v,k)
        assert r*r <= r/2 + F(k-1,16)
upper = n*(m+half)/2 + F(cap-n,16)
lower = n*(m-half)**2 + (n-1)*(sd-half)**2
print("admission cap",cap,"sum squares lower",float(lower),"upper",float(upper))
assert lower > upper

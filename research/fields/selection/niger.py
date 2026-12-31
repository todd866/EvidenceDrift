"""Audit public DIME SI.14 table. Use integer thousandths for rounding checks."""
from hashlib import sha256
from pathlib import Path
import re,sys
from decimal import Decimal

data=Path(sys.argv[1]).read_bytes()
if sha256(data).hexdigest()!="2899ba91febdd4dc0bcaa78e1bc58bca1543c8d75c49d942e1fd8b4921916b69":
    raise ValueError("Review changed DIME table")
rows=[]
for line in data.decode().splitlines():
    fields=line.split("&")
    if len(fields)!=12 or "m " not in fields[1]:
        continue
    def cell(i):
        est,se,p=re.findall(r"-?\d+\.\d+",fields[i])
        return int(Decimal(est)*1000), se,p
    cells=[cell(i) for i in (2,3,4,6,7,8)]
    rows.append(cells)
    print(len(rows),[x[0] for x in cells], "psychosocial increment SE,p",cells[4][1:])
assert len(rows)==12

def contrasts(c,p,f):
    return c,p,f,f-p,f-c,c-p
# Compatible examples, not estimates of unrounded coefficients.
for i,example in [(1,(153,213,257)),(3,(1484,1686,2064))]:
    observed=[x[0] for x in rows[i]]
    assert all(abs(a-b)<5 for a,b in zip(observed,contrasts(*example)))
    c,p,f=example
    print("core value for zero interaction",c+p-f,"monotone core range",0,min(c,p))
    # Continuous conservative enclosure from rounding of (F-P) and C.
    print("zero threshold bracket",observed[0]-observed[3]-10,observed[0]-observed[3]+10)

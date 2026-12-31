"""REGASSA secondary analysis versus Cochrane CD006237.pub4."""
from hashlib import sha256
from math import exp, sqrt
from urllib.request import urlopen
from xml.etree import ElementTree as ET
from itertools import product

url="https://pmc-oa-opendata.s3.amazonaws.com/PMC5749311.1/PMC5749311.1.xml"
with urlopen(url,timeout=30) as stream:
    raw=stream.read()
assert sha256(raw).hexdigest()=="ba5799c33938add009fbc31608e916bcf4cf36da5e848985a2f6ffc894d67f3e"
tables=[[[("".join(c.itertext())).strip() for c in row] for row in tab.iter("tr")]
        for tab in ET.fromstring(raw).iter("table-wrap")]
t2,t3=tables[1:3]
arms=["TAU","ICBT","PE"]
ability={r[0]:tuple(r[-3:]) for r in t3[-3:]}
review=[("244","7.2","2.3"),("242","7.2","2.2")]
assert [ability[k] for k in ("ICBT","PE")]==review
assert ability["TAU"]==("234","7.1","2.4")
print("work ability",ability)

# Figure 1, order as in Table 2, plus independent check from four sick-day levels.
flow=[(230,233,240),(156,183,175),(168,186,185)]
assert list(map(sum,flow))==[703,514,539]
assert [r[0] for r in t2[7:10]]==arms
possible=[]
for i,group in enumerate(flow):
    col=1+2*i
    sums=[sum(int(row[col]) for row in t2[j:j+4]) for j in (12,17,22)]
    assert tuple(sums)==group
    for r,n in zip(t2[7:10],group):
        e=int(r[col])
        p=int(r[col+1].replace(".",""))
        # Counts consistent with a percentage rounded to one decimal, ties included.
        options=[m for m in range(e,704) if abs(1000*e-p*m)*2<=m]
        print(i,r[0],e,n,round(100*e/n,2),r[col+1],min(options),max(options))
        assert (n in options)==(i<2)
        if i==2:
            possible.append(options)
totals=[sum(x) for x in product(*possible)]
print("12m implied total",min(totals),max(totals))
def risk(a,n,b,m):
    if not a or not b:
        a,n,b,m=a+.5,n+1,b+.5,m+1
    rr=(a/n)/(b/m)
    half=1.96*sqrt(1/a-1/n+1/b-1/m)
    return (rr,rr*exp(-half),rr*exp(half))
for args in [(0,13,1,15),(15,185,7,168),(13,186,7,168),(13,203,7,189)]:
    print(args,risk(*args))
ratios=[risk(15,e,7,u)[0] for u,i,e in product(*possible)]
print("PE/TAU RR from implied denominators",min(ratios),max(ratios))

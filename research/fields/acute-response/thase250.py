"""Published aggregate percentages only. Optional folder of PMC XML files as in mirroror.py."""
from hashlib import sha256
from math import erfc, sqrt, comb
from pathlib import Path
from urllib.request import urlopen
from xml.etree import ElementTree as ET
import sys

reviews = [
    ("PMC4158430.1","9d00291b931bc27dbc422f88daf3ec52bb729c5706a28eea50f38cf79ac3c4b7",
     ("Mirtazapine: 15-45 mg/day, N = 124","Sertraline: 50-200 mg/day, N = 126")),
    ("PMC4163971.1","9b23b2564c54f197dcc63fd09b545aede2c54b81f73b9d0c7ceaea7b6cbdbaa2",
     ("Mirtazapine: 126 participants","Sertraline: 124 participants")),
]
for name,digest,parts in reviews:
    url=f"https://pmc-oa-opendata.s3.amazonaws.com/{name}/{name}.xml"
    raw=(Path(sys.argv[1])/name).read_bytes() if sys.argv[1:] else urlopen(url,timeout=35).read()
    assert sha256(raw).hexdigest()==digest
    tables=[" ".join("".join(t.itertext()).split()) for t in ET.fromstring(raw).iter("table-wrap")]
    assert sum(all(p in t for p in parts) for t in tables)==1
    print(name,parts)

def events(n,tenths):
    # Nearest 0.1 percentage point. Include exact ties at either boundary.
    return [x for x in range(n+1) if abs(2000*x-2*tenths*n)<=n]

def tests(x,n,y,m):
    p=(x+y)/(n+m)
    z=abs(x/n-y/m)/sqrt(p*(1-p)*(1/n+1/m))
    w=[comb(n,i)*comb(m,x+y-i) for i in range(max(0,x+y-m),min(n,x+y)+1)]
    obs=comb(n,x)*comb(m,y)
    return round(erfc(z/sqrt(2)),5),round(sum(v for v in w if v<=obs)/sum(w),5)

# Manual transcription of APA 2000 Poster 26 and 2001 NR483 (M then S).
for year,n,m,r,s,a,b in [
    (2000,115,125,[374,409,504,130,374],[240,288,528,48,296],207,128),
    (2001,119,124,[361,403,513,126,378],[242,274,508,48,282],185,95)]:
    print(year,"response weeks 3,4,8 and remission weeks 2,8")
    for k,l in zip(r,s):
        [x],[y]=events(n,k),events(m,l)
        print(x,n,y,m,tests(x,n,y,m))
    print("adverse at treated N",events(n,a),events(m,b))
    rows=[(i,250-i,x,y,tests(x,i,y,250-i)) for i in range(n,251-m)
          for x in events(i,a) for y in events(250-i,b)]
    print("compatible allocations if same-arm treatment and all randomised denominators",rows)

# Existing transcription of the mirtazapine review, analyses 2.1 and 2.2.
from contextlib import redirect_stdout
from io import StringIO
with redirect_stdout(StringIO()):
    from check import pool, data
behnke,thase=data[9:11]
assert thase==(124,126,47,40,61,63)
for j in (2,4):
    for n,m in [(124,126),(126,124)]:
        result=pool([(*behnke[:2],*behnke[j:j+2]),(n,m,*thase[j:j+2])])
        print(j,n,m,[round(v,4) for v in result[:4]])
        printed=tuple(round(v,2) for v in result[:3])
        assert printed=={(2,124):(1.45,1.04,2.02),(2,126):(1.42,1.02,1.98),
                         (4,124):(.97,.70,1.35),(4,126):(.94,.68,1.32)}[j,n]
assert [(i,k,x,y) for i,k,x,y,_ in rows]==[(124,126,23,12)]
for j,target in [(2,(1.40,1.00,1.94)),(4,(.94,.68,1.32))]:
    matches=[]
    for i in range(thase[j]+1,250-thase[j+1]):
        r=pool([(*behnke[:2],*behnke[j:j+2]),(i,250-i,*thase[j:j+2])])
        if tuple(round(v,2) for v in r[:3])==target:
            matches.append(i)
    print("fixed events, compatible mirtazapine arm sizes, positive cells",j,matches)
    assert matches==([] if j==2 else [126])

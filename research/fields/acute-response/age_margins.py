"""Check published aggregate margins. No individual records or model refit."""
from hashlib import sha256
from urllib.request import urlopen
import xml.etree.ElementTree as ET
from fractions import Fraction

raw = urlopen("https://pmc-oa-opendata.s3.amazonaws.com/PMC2725270.2/PMC2725270.2.xml", timeout=30).read()
assert sha256(raw).hexdigest()=="5262e47f2b02eead3211c83c491f6623aba442ea81fc1fc881d09acbf0b500e1"
tables = list(ET.fromstring(raw).iter("table-wrap"))
def row(t,i):
    cells = list(tables[t-1].iter("tr"))[i]
    return ["".join(c.itertext()).strip() for c in cells]
def counts(t,i):
    return tuple(int(row(t,i)[j].replace(" ","")) for j in (1,2,4,5))
def rd(r):
    a,b,c,d = r
    return 1000*(Fraction(a,b)-Fraction(c,d))
def residual(parent,*parts):
    return tuple(a-sum(xs) for a,*xs in zip(parent,*parts))

all_psych = counts(4,4)
assert all_psych == (314,50043,197,27164)
print("All psychiatric",float(rd(all_psych)),row(4,4)[-1])
blocks = [[counts(6,i+j) for j in range(10)] for i in (3,14,25)]
for b in blocks:
    assert residual(b[1],b[2],b[7]) == (0,25,0,20)
    assert residual(b[2],*b[3:7]) == (0,0,0,0)
    assert residual(b[7],*b[8:10]) == (0,0,0,12)
for r,i,h in zip(*blocks):
    assert r[0]==i[0]+h[0] and r[2]==i[2]+h[2]
    assert r[1::2]==i[1::2]==h[1::2]
b = blocks[0]
assert residual(all_psych,b[0],b[1]) == (0,0,0,0)
for i in (3,5,10):
    print(row(6,i)[0],float(rd(counts(6,i))),row(6,i)[-1])
print("Interaction",row(7,2))

# Allocate 6 ideation-only and 5 behaviour events in opposite directions.
# These are constructed counts, incompatible with the observed joint table.
def swap(y,o,k):
    a,b,c,d = y
    e,f,g,h = o
    return (a-k,b,c+k,d),(e+k,f,g-k,h)
for group,k in zip(blocks,(11,6,5)):
    y,o = group[0],group[7]
    yy,oo = swap(y,o,k)
    assert residual(tuple(a+b for a,b in zip(y,o)),yy,oo)==(0,0,0,0)
    for before,after in [(y,yy),(o,oo)]:
        assert before[0]+before[2]==after[0]+after[2]
        assert 0<=after[0]<=after[1] and 0<=after[2]<=after[3]
    print(k,yy,oo,float(rd(yy)),float(rd(oo)))
assert next(k for k in range(22) if rd(swap(b[0],b[7],k)[0])<0)==10
assert next(k for k in range(22) if rd(swap(b[0],b[7],k)[1])>0)==11
# If nesting differs only by non-events, even expanding both older denominators
# to absorb all 25 and 20 or shrinking placebo by 12 preserves the crude sign.
assert all(rd((12,t,24,c)) < 0 for t in range(3907,3933) for c in range(2385,2418))

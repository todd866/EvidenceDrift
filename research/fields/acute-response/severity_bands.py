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

# Tables 6 and 9. Breakdown uses mutually exclusive worst recorded events.
from math import sqrt
def var_mean(i,b,n,w):
    # Independent-person illustration only, ignores trial and drug structure.
    return (i+w*w*b - Fraction((i+w*b)**2,n))/(n*(n-1))
def show(j):
    r = counts(6,j)
    i,n,k,m = counts(6,j+11)
    b,n2,d,m2 = counts(6,j+22)
    assert r == (i+b,n,k+d,m) and (n,m)==(n2,m2)
    x,y = rd((i,n,k,m)),rd((b,n,d,m))
    turn = -x/y if y!=0 and -x/y>=1 else None
    print(row(6,j)[0], "ideation, behaviour, crossing",float(x),float(y),turn)
    for w in (1,2):
        point = x+w*y
        se = 1000*sqrt(var_mean(i,b,n,w)+var_mean(k,d,m,w))
        print("weight",w,"score/1000",*(round(z,4) for z in
              (float(point),float(point)-1.96*se,float(point)+1.96*se)))
    return x+y, x+2*y, turn

bands = [3,6,7,8,9,11,12]
results = {j:show(j) for j in bands}
assert [j for j,(a,b,t) in results.items() if a*b<0]==[8]
assert [j for j,(a,b,t) in results.items() if t is not None]==[7,8,9]
show(5)
for j in (17,21,25,27):
    print(row(9,j)[0],row(9,j)[1::3])
print("Age interaction, behaviour",row(7,8))

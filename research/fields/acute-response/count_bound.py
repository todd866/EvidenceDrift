"""Check the synthetic Lean witnesses against the public tables and test every count pair."""
from ast import literal_eval
from hashlib import sha256
from fractions import Fraction
from pathlib import Path
import re
from statistics import mean, stdev
from urllib.request import urlopen
import xml.etree.ElementTree as ET

url = "https://pmc-oa-opendata.s3.amazonaws.com/PMC9068169.1/PMC9068169.1.xml"
raw = urlopen(url, timeout=30).read()
assert sha256(raw).hexdigest() == "167d554cde41d3419d2630458db5a0750d8ae2e556c8d2a924be1bb58b5760fc"
tables = list(ET.fromstring(raw).iter("table-wrap"))
age = list(tables[0].iter("tr"))[2]
scores = list(tables[2].iter("tr"))[2:5]
src = Path(__file__).with_name("CountBound.lean").read_text()
def vector(name):
    return literal_eval(re.search(r"^def "+name+r" .*?:= (\[.*?\])$",src,re.M|re.S)[1])

def check(xs,row,col):
    m,s = map(float,"".join(row[col].itertext()).replace("−","-").split("±"))
    assert len(xs)==16 and abs(mean(xs)-m)<=.00500001 and abs(stdev(xs)-s)<=.00500001

out = {}
for col,arm in enumerate("TC",1):
    ages = vector("age"+arm)
    assert len(ages)==11
    for k,values in enumerate(ages):
        check(values,age,col)
        assert sum(a>=65 for a in values)==k
        if k==0:
            continue
        pairs = vector(arm.lower()+("10" if k==10 else "9"))
        x,y = zip(*pairs)
        for xs,row in zip([x,y,[b-a for a,b in pairs]],scores,strict=True):
            check(xs,row,col)
        effects = []
        for order in [sorted(values), sorted(values,reverse=True)]:
            ix = [a-b for age_i,(a,b) in zip(order,pairs,strict=True) if age_i>=65]
            effects.append(Fraction(sum(ix),k))
        out[arm,k] = min(effects),max(effects)

reversible = []
for k in range(1,11):
    for j in range(1,11):
        low = out["T",k][0]-out["C",j][1]
        high = out["T",k][1]-out["C",j][0]
        if low<0<high:
            reversible.append((k,j))
        else:
            assert (k,j)==(10,10) and low==Fraction(1,10)
        print(k,j,low,high)
assert len(reversible)==99
# Exact arithmetic for the two limits using outer rounding endpoints
for m,s in [(53505,15395),(57445,10295)]:
    assert 75*s*s < 176*(65000-m)**2
assert Fraction(6745-1695,1000)-Fraction(3*(3305+3425),4000)==Fraction(1,400)

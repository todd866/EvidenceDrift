"""Check study identity, contrast orientation and event counts from public sources."""
from hashlib import sha256
import json
from math import exp, log, sqrt
from urllib.request import urlopen
from xml.etree import ElementTree as ET

def flat(e):
    return " ".join("".join(e.itertext()).split())

def source(accession, digest):
    path = f"https://pmc-oa-opendata.s3.amazonaws.com/{accession}.1/{accession}.1.xml"
    raw = urlopen(path, timeout=45).read()
    if sha256(raw).hexdigest() != digest:
        raise ValueError("Source changed")
    return ET.fromstring(raw)

d = source("PMC4169791","45d4b3581d0969d504fe501ee5f08660f6a85543dbe23be7f16ffdefc4c39c33")
e = source("PMC4164382","80e84d1b5985efb0e456ebce686d653ae8fdd788b521323ef9cc1768ad7d954e")
obs = source("PMC6165742","37dbed02ccf1834c6daf0a17fca9ac6e078433775cbcdb893dc532c1efe124de")
reg = json.load(urlopen("https://clinicaltrials.gov/api/v2/studies/NCT00073411",timeout=45))["protocolSection"]
assert reg["identificationModule"]["orgStudyIdInfo"]["id"] == "7978"
assert any("CSFQ" in row["measure"] for row in reg["outcomesModule"]["secondaryOutcomes"])
assert any("HMCR" in flat(p) and "CSFQ" in flat(p) for p in d.iter("p"))
for root in [d,e]:
    refs = [flat(r) for r in root.iter("ref")]
    for key in ["17563128","17288694","17559755"]:
        print(key,next(r[:34] for r in refs if key in r))

def comparison(root, number, drug):
    table, = [
        t for t in root.iter("table-wrap") if flat(t).startswith(f"Comparison {number}Failure")]
    row = next(r for r in table.iter("tr") if drug in flat(r))
    cells = [flat(cell) for cell in row]
    return tuple(map(int,cells[1:3])), tuple(map(float,cells[-1].replace("[","").replace("]","").replace(",","").split()))

for i in [3,4]:
    n,a = comparison(d,i,"Escitalopram")
    m,b = comparison(e,i+1,"Duloxetine")
    assert n == m
    rev = [1/a[0],1/a[2],1/a[1]]
    # Rounded reciprocal pairs must have products bracketing one.
    compatible = [(x-.005)*(y-.005) <= 1 <= (x+.005)*(y+.005)
                  for x,y in zip((a[0],a[2],a[1]),b)]
    assert compatible == [True, True, i==4]
    print("reciprocal within rounding",compatible)
    print(n,rev,b)
    se = log(a[2]/a[1])/3.92
    print("hypothetical duplicate CI", [rev[0]*exp(z*se/sqrt(2)) for z in (-1.96,1.96)])
print("dropout",comparison(d,8,"Escitalopram"),comparison(d,10,"Escitalopram"))

def odds(x,n,y,m):
    ratio = x*(m-y)/(y*(n-x))
    width = 1.96*sqrt(sum(1/i for i in [x,n-x,y,m-y]))
    return ratio,ratio*exp(-width),ratio*exp(width)

row, = [[flat(z) for z in r] for r in d.iter("tr") if "loss of sexual interest" in flat(r).lower() and "HMCR" in flat(r)]
events = list(map(int,row[2:6]))
assert events == [14,273,11,274]
print("interest",odds(*events))
# Clayton et al., PMID 17627739, abstract Results, manually transcribed.
print("CSFQ",odds(17,51,19,39))
t = obs.findall(".//table-wrap")[1]
rows = [[flat(c) for c in r] for r in t.iter("tr")]
assert rows[0][1:3]==["Duloxetine","Escitalopram"]
pos = next(i for i,r in enumerate(rows) if r and r[0]=="Clinical remission")
no,yes = [[int(k.split()[0]) for k in r[1:3]] for r in rows[pos+1:pos+3]]
print("observed symptom remission",odds(yes[0],yes[0]+no[0],yes[1],yes[1]+no[1]))

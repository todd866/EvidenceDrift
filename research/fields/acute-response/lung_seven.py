"""Check the synthetic Lean witnesses against the public tables and screen citations."""
from ast import literal_eval
from hashlib import sha256
from json import load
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
src = Path(__file__).with_name("LungSeven.lean").read_text()
def vector(name):
    return literal_eval(re.search(r"^def "+name+r" .*?:= (\[.*\])$",src,re.M)[1])

for column, arm in enumerate("TC",1):
    ages, pre, post = [vector(k+arm) for k in ("age","pre","post")]
    delta = [y-x for x,y in zip(pre,post)]
    for row, values in zip([age]+scores,[ages,pre,post,delta],strict=True):
        m,s = map(float,"".join(row[column].itertext()).replace("−","-").split("±"))
        assert len(values)==16 and abs(mean(values)-m)<=.00500001 and abs(stdev(values)-s)<=.00500001
    print(arm, "overall improvement", -mean(delta))
    for group in (["treated"] if arm=="T" else ["controlA","controlB"]):
        idx = vector(group)
        ordered = idx+[i for i in range(16) if i not in idx]
        allocation = dict(zip(ordered,sorted(ages,reverse=True),strict=True))
        older = [i for i in range(16) if allocation[i]>=65]
        assert len(older)==4 and mean(pre[i] for i in older)==13.5
        print(group, "older improvement", -mean(delta[i] for i in older))

# Live metadata can change. Print candidate overlaps for manual inspection.
api = "https://www.ebi.ac.uk/europepmc/webservices/rest/MED/38280276/references?format=json&pageSize=500"
records = load(urlopen(api,timeout=30))
refs = records["referenceList"]["reference"]
assert records["hitCount"]==len(refs)
print("references, titled",len(refs),sum(bool(r.get("title")) for r in refs))
for r in refs:
    if (r.get("id") in {"34616460","36647953","34837899"} or
        re.search("reminiscence|thoracoscop|preoperative|pre.diagnos|lung cancer",r.get("title",""),re.I)):
        print(r["citedOrder"], r.get("title"))

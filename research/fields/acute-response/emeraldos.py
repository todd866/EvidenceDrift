"""Check two pinned public articles and the public aggregate EMERALD registry record."""
from decimal import Decimal as D
from hashlib import sha256
import json
import sys
from urllib.request import urlopen
import xml.etree.ElementTree as ET


def xml(pmc, digest):
    key = f"PMC{pmc}.1"
    with urlopen(f"https://pmc-oa-opendata.s3.amazonaws.com/{key}/{key}.xml", timeout=30) as response:
        data = response.read()
    assert sha256(data).hexdigest() == digest
    return ET.fromstring(data)


def text(node):
    return " ".join("".join(node.itertext()).split())


trial = xml(9553388, "cd0eaa88051d90a0d915f166b3fa6ff42297cd76d82dfa94827244808ec45907")
review = xml(9560885, "fd45d586da41dcb94cfc3b9367d136d8b8b6b8080cdc01af44f0a02c57f2b11b")
assert any("not statistically significant" in text(p) and "alpha level of .0001" in text(p)
           for p in trial.iter("p"))
paragraph, = [p for p in review.iter("p") if "prespecified interim OS" in text(p)]
assert "significant improvement with elacestrant" in text(paragraph)
assert any(x.get("rid") == "CR40" for x in paragraph.iter("xref"))
matches = [r.get("id") for r in review.iter("ref")
           if any(x.text == "35584336" for x in r.iter("pub-id"))]
assert matches == ["CR40", "CR85"]
assert "NCT0377893b1" in text(paragraph)
if len(sys.argv) > 1:
    with open(sys.argv[1]) as f:
        data = json.load(f)
else:
    with urlopen("https://clinicaltrials.gov/api/v2/studies/NCT03778931", timeout=30) as response:
        data = json.load(response)
assert data["protocolSection"]["identificationModule"]["nctId"] == "NCT03778931"
m, = [m for m in data["resultsSection"]["outcomeMeasuresModule"]["outcomeMeasures"]
      if m["title"] == "Overall Survival in ESR1-mut Participants"]
a, = m["analyses"]
assert "profile likelihood" in a["groupDescription"].lower()
vals = [a[k] for k in ("paramValue", "ciLowerLimit", "ciUpperLimit", "pValue")]
assert vals == ["0.592", "0.361", "0.958", "0.0325"] and all(v in text(paragraph) for v in vals)
hr, lo, hi, p = map(D, vals)
half = D("0.0005")
assert (hr-half)**2 > (lo+half)*(hi+half)
assert D("0.0001") < p < D("0.05")
print("Matched interim analysis", vals, "references", matches)
print("Nominal threshold met. Allocated interim threshold missed.")

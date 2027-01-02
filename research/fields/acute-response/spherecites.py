"""Read Europe PMC open full texts and retain aggregate matching metadata only."""
import json
from pathlib import Path
import re
import time
from urllib.request import urlopen
from urllib.parse import urlencode
import xml.etree.ElementTree as ET

api = "https://www.ebi.ac.uk/europepmc/webservices/rest/"
source = Path("s0.json")
if not source.exists():
    source.write_bytes(urlopen(api+"search?"+urlencode(dict(query="CITES:34933868_MED",format="json",pageSize=1000)),timeout=45).read())
data = json.loads(source.read_text())
rows = data["resultList"]["result"]
assert len(rows) == data["hitCount"]
ids = {r["pmcid"] for r in rows if r.get("pmcid") and r["isOpenAccess"]=="Y"}
out = Path("capture.json")
results = json.loads(out.read_text()) if out.exists() else {}
for pmc in sorted(ids):
    if pmc in results:
        continue
    try:
        archive = "https://pmc-oa-opendata.s3.amazonaws.com/"
        try:
            xml = urlopen(api+pmc+"/fullTextXML", timeout=18).read()
        except OSError:
            xml = urlopen(f"{archive}{pmc}.1/{pmc}.1.xml", timeout=18).read()
        root = ET.fromstring(xml)
        body = root.find("body")
        assert body is not None and pmc in ["PMC"+(x.text or "").removeprefix("PMC") for x in root.iter("article-id") if x.get("pub-id-type") in ("pmcid","pmc")]
        text = " ".join(" ".join(body.itertext()).lower().split()).replace("·",".")
        terms = [r"neo[ -]?sphere",r"(?<![\d.])0\.82(?!\d)",r"(?<![\d.])2\.05(?!\d)"]
        bits = [bool(re.search(t,text)) for t in terms]
        units = [" ".join(" ".join(x.itertext()).lower().split()).replace("·",".")
                 for x in body.iter() if x.tag in ("p","tr","caption")]
        pair = any(all(re.search(t,u) for t in terms[1:]) for u in units)
        results[pmc] = bits + [pair]
        out.write_text(json.dumps(results,sort_keys=True))
    except Exception as exc:
        print(pmc,type(exc).__name__,flush=True)
    time.sleep(.35)
assert set(results) <= ids
print(len(rows), len(ids), len(results))
for col in [(0,), (1,2), (0,1,2), (3,)]:
    print(col, [k for k,v in results.items() if all(v[i] for i in col)])

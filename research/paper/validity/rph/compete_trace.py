"""Recheck the frozen citation frame and count direct body references in PMC."""
import json
import re
from urllib.parse import urlencode
from urllib.request import urlopen
from xml.etree import ElementTree as ET
from fertility import fetch

FRAME = """43213766 42640814 42556689 42479946 42431248 42334867 42275665
42462333 41968377 42367428 42154132 42166987 42082071 42330179 41908323
41606669 41565309 41399612 41364624 41094505 40869589""".split()
EP = "https://www.ebi.ac.uk/europepmc/webservices/rest/"


def get(url):
    with urlopen(EP+url,timeout=30) as response:
        return json.load(response)


def paragraphs(root):
    refs={r.get("id") for r in root.findall(".//ref") if re.search(
        r"10\.1371/journal\.pmed\.1004630\b|\b40561125\b|compete open",
        ET.tostring(r,encoding="unicode"),re.I)}
    return len(refs),sum(any(refs.intersection(x.get("rid","").split())
                              for x in p.findall(".//xref"))
                         for p in root.findall("./body//p"))


def run():
    r=get("MED/40561125/citations?format=json&pageSize=1000")
    hits=r["citationList"]["citation"]
    if len(hits)!=r["hitCount"]:
        raise ValueError("paginate before comparing")
    current={a["id"] for a in hits if a["source"]=="MED"}
    print("added",sorted(current-set(FRAME)),"missing",sorted(set(FRAME)-current))
    q="SRC:MED AND ("+" OR ".join("EXT_ID:"+x for x in FRAME)+")"
    records=get("search?"+urlencode(dict(query=q,format="json",resultType="core",
                                         pageSize=100)))["resultList"]["result"]
    if {a["id"] for a in records}!=set(FRAME):
        raise ValueError("incomplete record retrieval")
    for a in records:
        pmc=a.get("pmcid")
        print(a["id"],pmc,paragraphs(ET.fromstring(fetch(pmc,"xml"))) if pmc else "metadata")


if __name__=="__main__":
    run()

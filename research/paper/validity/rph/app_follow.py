"""Follow 37014639 and flag candidate numeric reuse, without keeping paragraphs."""
import csv
import json
import re
import sys
from pathlib import Path
from xml.etree import ElementTree as ET

from forward import context


def records(folder):
    raw = json.loads((folder/"app-refs.json").read_text())
    rows = raw["citationList"]["citation"]
    meta = json.loads((folder/"app-citers.json").read_text())["resultList"]["result"]
    lookup = {r["id"]:r for r in meta}
    ids = {(r["source"],r["id"]) for r in rows}
    if (len(ids) != len(rows) or len(rows) != raw["hitCount"] or
        len(meta) != len(lookup) or set(lookup) != {k for source,k in ids if source=="MED"}):
        raise ValueError("incomplete or duplicate citations")
    for source,k in sorted(ids):
        m = lookup.get(k,{})
        code = m.get("pmcid","")
        f = folder/(code+".xml")
        if not code or not f.is_file():
            yield source,k,code,m.get("doi",""),"preprint" if source=="PPR" else "unread","","",""
            continue
        root = ET.parse(f)
        if k not in [x.text for x in root.iter("article-id") if x.get("pub-id-type")=="pmid"]:
            raise ValueError(k)
        ref,n = context(root,"37014639","10.1001/jamanetworkopen.2023.6805",
                        "accuracy of prehospital triage of adult")
        body = root.find("body")
        parents = {child:node for node in body.iter() for child in node}
        blocks = set()
        for x in body.iter("xref"):
            if set(x.get("rid","").split()) & set(ref.split()):
                while x in parents and x.tag not in ("p","td","title","caption"):
                    x = parents[x]
                blocks.add(x)
        s = " ".join("".join(p.itertext()) for p in blocks)
        hits = sorted(set(re.findall(r"(?<![\d.])(?:0?\.95|0?\.85|31\.8|26\.8|20\.9|20\.4|5%|15%)(?!\d)",s)))
        yield source,k,code,m.get("doi",""),"linked" if n else "unresolved",ref,n," ".join(hits)


def emit(folder):
    w = csv.writer(sys.stdout,lineterminator="\n")
    w.writerow("source id pmcid doi status reference mentions numeric_candidates".split())
    w.writerows(records(folder))


if __name__=="__main__":
    emit(Path(sys.argv[1]))

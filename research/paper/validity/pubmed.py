"""Retrieve candidate abstracts, including protocols, without overwriting prior responses."""
from pathlib import Path
from urllib.request import urlopen
from urllib.parse import urlencode
from xml.etree import ElementTree as ET
import time,json,re
from collections import Counter

def text(node):return " ".join("".join(node.itertext()).split()) if node is not None else ""
def papers(pmids):
    root=Path("pubmed")
    root.mkdir(exist_ok=True)
    for i in range(0,len(pmids),80):
        ids=pmids[i:i+80]
        path=root/f"{i}.xml"
        if not path.exists():
            for j in range(4):
                try:
                    time.sleep(1+j*4)
                    url="https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?"+urlencode({"db":"pubmed","id":",".join(ids),"retmode":"xml"})
                    with urlopen(url,timeout=60) as f:b=f.read()
                    assert ET.fromstring(b).tag=="PubmedArticleSet"
                    path.write_bytes(b)
                    break
                except Exception:
                    if j==3:raise
        for a in ET.parse(path).findall(".//MedlineCitation"):
            k=a.findtext("PMID")
            assert k in ids
            title=text(a.find("Article/ArticleTitle"))
            abstract=" ".join(text(e) for e in a.findall("Article/Abstract/AbstractText"))
            yield k,{"title":title,"abstract":abstract,"tags":[text(x) for x in a.findall("Article/PublicationTypeList/PublicationType")]}
if __name__=="__main__":
    c=json.loads(Path("candidates.json").read_text())
    pmids=sorted(set(sum(c.values(),[])))
    p=dict(papers(pmids))
    print("requested, retrieved, abstract",len(pmids),len(p),sum(bool(v["abstract"]) for v in p.values()))
    Path("papers.json").write_text(json.dumps(p))
    hits=Counter()
    for trial,ids in c.items():
        matches=[p[k] for k in ids if k in p and trial in p[k]["abstract"].upper()]
        hits[bool(matches),any("Randomized Controlled Trial" in x["tags"] for x in matches)]+=1
    print("literal NCT in abstract, also indexed RCT",hits)

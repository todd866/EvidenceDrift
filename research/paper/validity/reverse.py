"""Search PubMed without conditioning on registry references. Cache by query content."""
import hashlib,json,re,time
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import urlopen
from xml.etree import ElementTree as ET
from pubmed import text

def request(endpoint,params):
    url="https://eutils.ncbi.nlm.nih.gov/entrez/eutils/"+endpoint+".fcgi?"+urlencode(dict(db="pubmed",**params))
    cache=Path("reverse")/hashlib.sha256(url.encode()).hexdigest()
    if not cache.exists():
        for attempt in range(5):
            try:
                time.sleep(0.6+attempt*4)
                with urlopen(url,timeout=75) as f:b=f.read()
                if endpoint=="esearch":assert "idlist" in json.loads(b)["esearchresult"]
                else:assert ET.fromstring(b).tag=="PubmedArticleSet"
                cache.write_bytes(b)
                break
            except Exception:
                if attempt==4:raise
    return cache.read_bytes()

def main():
    Path("reverse").mkdir(exist_ok=True)
    assert hashlib.sha256(Path("sample.json").read_bytes()).hexdigest()=="e613195afc1f437b501d747120712bf43300a5336c00ad96df34e71e4c8cb490"
    ids=sorted(sum(json.loads(Path("sample.json").read_bytes()).values(),[]))
    assert len(set(ids))==1000
    hits=set()
    for i in range(0,len(ids),25):
        q=" OR ".join(f"{k}[si] OR {k}[tiab]" for k in ids[i:i+25])
        ans=json.loads(request("esearch",dict(term=q,retmode="json",retmax=9999)))["esearchresult"]
        assert not ans.get("errorlist",{}).get("fieldsnotfound") and len(ans["idlist"])==int(ans["count"])
        hits.update(ans["idlist"])
        print(i+25,len(hits),flush=True)
    papers={}
    for i in range(0,len(hits),80):
        batch=sorted(hits)[i:i+80]
        xml=ET.fromstring(request("efetch",dict(id=",".join(batch),retmode="xml")))
        for a in xml.findall(".//MedlineCitation"):
            pmid=a.findtext("PMID")
            assert pmid in batch
            tags=[text(x) for x in a.findall("Article/PublicationTypeList/PublicationType")]
            fields={"title":text(a.find("Article/ArticleTitle")),"abstract":" ".join(text(x) for x in a.findall("Article/Abstract/AbstractText")),"si":" ".join(text(x) for x in a.findall(".//AccessionNumber"))}
            links={k:sorted(set(re.findall(r"(?<![A-Z0-9])NCT[0-9]{8}(?![A-Z0-9])",v.upper()))&set(ids)) for k,v in fields.items()}
            papers[pmid]=dict(**fields,tags=tags,links=links)
    print("found, retrieved",len(hits),len(papers))
    assert set(papers)==hits
    Path("reverse.json").write_text(json.dumps(papers))
if __name__=="__main__":main()

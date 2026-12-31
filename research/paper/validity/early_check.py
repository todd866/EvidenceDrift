"""Check literal source anchors. Labels and interpretations still require adjudication."""
from protocol_check import docs,early,read,strict,Path,hashlib,re
from xml.etree import ElementTree as ET
def norm(t):return " ".join(t.lower().split())
def check():
    m=read("early_manifest.json")
    assert len(m)==20 and len({x[0] for x in m})==18
    assert {k for k in strict if early[k]}==set("NCT03435445 NCT03719352 NCT04120337 NCT04263493 NCT05162924".split())
    for k,u,dt,upload,h in m:
        p=Path("early",k+"-"+u.split("/")[-1])
        assert hashlib.sha256(p.read_bytes()).hexdigest()==h
    for study,page,phrase in [
        ("NCT03435445-SAP_001",2,"Hochberg"),
        ("NCT03719352-Prot_SAP_ICF_000",5,"7 days"),
        ("NCT04120337-SAP_000",4,"efficacy of removal"),
        ("NCT04120337-SAP_000",4,"two weeks after implant removal"),
        ("NCT04263493-Prot_SAP_000",5,"uA=76 %"),
        ("NCT04263493-Prot_SAP_000",7,"relative to the uninjured side"),
        ("NCT05162924-Prot_000",2,"pain intensity and disability")]:
        assert norm(phrase) in norm(read("early/"+study+".json")[page-1]),study
    for n,digest,phrase in [
        ("7677024","a23ecc3aea7c033c2f8b0bfb9ceee2a939d8c0d17f26fa67abb45e1f439b79db","Bonferroni"),
        ("9527454","915793c5d3780e356e3105c2f547d240f8f3ecb35f87d4407539db8acda53209","2-week follow-up")]:
        xml=Path(n+".xml").read_bytes()
        assert hashlib.sha256(xml).hexdigest()==digest
        assert norm(phrase) in norm("".join(ET.fromstring(xml).find("body").itertext()))
    for pmid,phrase in [("34553614","7 days"),("38353060","-2.2 cm"),("38369221","Oswestry Disability Index"),("35960174","efficacy (secondary outcomes)")]:
        assert norm(phrase) in norm(read("papers.json")[pmid]["abstract"]),pmid
    print("Verified 20 file digests, five trial links, seven document passages and six article anchors.")
if __name__=="__main__":check()

"""Check JATS totals and source identities. Run on public aggregate XML."""
from pathlib import Path
import sys
import json
import urllib.request
from xml.etree import ElementTree as ET
from scipy.stats import fisher_exact, chi2_contingency
from readmit import screen, text, replay

REFERENCES = {
    10:"10.1056/NEJMsa052049",
    11:"10.2106/JBJS.F.01225",
    12:"10.1111/j.1553-2712.2010.00918.x",
    13:"10.1097/TA.0000000000000956",
    14:"10.1097/TA.0000000000001161",
}


def check(base):
    replay(base)
    def article(number):
        return ET.parse(base/f"PMC{number}.xml")
    def table(num,i):
        return [[text(c) for c in row] for row in list(article(num).iter("table-wrap"))[i-1].iter("tr")]
    refs = json.load(urllib.request.urlopen("https://api.crossref.org/works/10.1001/jama.2026.4079",timeout=25))
    keyed = {r["key"]:r.get("DOI") for r in refs["message"]["reference"]}
    assert all(keyed[f"joi260020r{i}"]==doi for i,doi in REFERENCES.items())
    assert (1,211504,141494,79123,9113) in screen(article(4767566))
    data = table(4767566,1)
    for start,end in ((2,10),(10,12),(12,17),(23,25),(25,30)):
        totals = tuple(sum(int(r[-i].split()[0]) for r in data[start:end]) for i in (4,3,2))
        assert totals == (209363,139040,70323)
    assert data[32][-2].startswith("14086 ") and table(4767566,2)[1][-1]=="N=55638"
    assert table(4767566,3)[-1][2]=="0.1573"
    assert "24,883 (47.0%)" in text(article(4122620).getroot())
    assert any(row[0].lower()=="hip fracture" and row[1].startswith("86 ") and row[2].startswith("44 ")
               for row in table(5025484,2))
    for counts,p in [((24883,28031),.002692),((27,33),.149646)]:
        assert abs(fisher_exact([[44,86],counts]).pvalue-p)<1e-6
    for non,p in [([1875,2133,858],.341741),([1955,2227,896],.345746)]:
        assert abs(chi2_contingency([non,[65,93,37]]).pvalue-p)<1e-6
    assert "complementary log-log" in text(list(article(3673816).iter("table-wrap"))[3])
    assert any("3.641" in row for row in table(3673816,4))
    print("Checked 81 available XML files, five keyed citations, source cells and sensitivity tests")


if __name__ == "__main__":
    check(Path(sys.argv[1]))

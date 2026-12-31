"""Aggregate overlap only. Excavation labels stay in memory."""
from fractions import Fraction
from math import comb
from pathlib import Path
import re
import sys
import xml.etree.ElementTree as ET
import pymupdf as pdf


def text(path):
    body = ET.parse(path).find(".//body")
    return " ".join("".join(body.itertext()).split())


def overlap(folder):
    discussion = text(folder/"s.xml")
    enamel = discussion.split("Of 17 studied individuals (13 incomplete burials and four crania, ")[1].split(", of which")[0]
    early = text(folder/"5515717.xml").split("The Vanuatu skeletal samples ")[1].split(" were analyzed")[0]
    assert "displaced during quarrying" in text(folder/"5882562.xml")
    assert "four represented by incomplete burials" in discussion
    with pdf.open(folder/"v.pdf") as d:
        late = " ".join(d[14].get_text().split()).split("four of them were analyzed here (")[1].split(")")[0]
        assert "eight from Teouma" in " ".join(d[8].get_text().split())
    def labels(s):
        return set(re.findall(r"\bB\d+[A-Z]?\b",s))
    a,b,c = map(labels,(enamel,early,late))
    assert len(b)==3 and len(c)==4 and b.isdisjoint(c)
    return len(a),len(a&b),len(a&c),len(a-(b|c))


def stone(path):
    # Table 1, p.212. Manual input by context, West New Britain vs Banks.
    midden,fill = (13,2),(12,1)
    with pdf.open(path) as d:
        s = " ".join(d[152].get_text().split())
        assert "Twenty-eight artefacts (25 from Kutau/Bao, two artefacts from Vanua Lava and one artefact from Gaua)" in s
    assert tuple(map(sum,zip(midden,fill)))==(25,3)
    return midden,fill


def miss(n,k,m,odds=1):
    """Fixed size m from n including k flagged units. Weight each set by odds**hits."""
    weights = [comb(k,j)*comb(n-k,m-j)*Fraction(odds)**j for j in range(min(m,k)+1)]
    return weights[0]/sum(weights)


def run(folder):
    print("enamel crania, matched early, matched later, unmatched",overlap(folder))
    for group,(a,b) in zip(("midden","burial fill"),stone(folder/"t.pdf")):
        print(group,a,b,f"{a/(a+b):.4f}")
    print("max pieces per West New Britain parent, min parents, min share vs 3 Banks parents")
    for cap in (1,2,4,8,9,13,25):
        n = (25+cap-1)//cap
        print(cap,n,f"{n/(n+3):.4f}")
    print("hypothetical uniform draw, probability of missing all four")
    for m in (2,4,8,9):
        print(m,miss(17,4,m),f"{float(miss(17,4,m)):.4f}")
    print("fixed four, relative weight per flagged inclusion, miss probability")
    for w in (Fraction(1,4),Fraction(1,2),1,2,4):
        print(w,f"{float(miss(17,4,4,w)):.4f}")


if __name__ == "__main__":
    run(Path(sys.argv[1]))

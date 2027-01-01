"""Europe PMC CITES:29098316_MED AND OPEN_ACCESS:Y, 2027-01-01 UTC.
Frozen PMCID set. Use public PMC .1 XML, or existing copies in cwd.
"""

from pathlib import Path
from urllib.request import urlopen
from hashlib import sha256
import re
from xml.etree import ElementTree as ET

ids = (
    """13441121 13238219 13038969 12883039 12719310 13097200 12525237 12524399 12501067
12495625 12439457 12328788 12703386 12288449 12099620 11854110 11866254 11807992
12536590 11345389 11236232 11121563 11119755 10970362 10928905 10960172 10771839
10741722 10562676 10494331 10587307 10504067 10272956 10303519 10034150 10186655
9901162 9816570 9650219 9526621 9284813 9454757 8989707 8954976 8771527 9102612
8776217 8627072 8698871 8600814 8616294 8551378 8575014 8464305 8660616 8418507
8381364 8315724 8516113 8468408 8101145 8373341 8183929 7876988 8100793 7976566
7910102 7723683 7643398 7716629 7581697 7600616 7531269 7521476 7503587 7456927
7891531 8674396 7723682 7607276 7429705 7549879 7521983 7408140 7248317 7370736
7285985 7470003 7412919 7154007 7345955 7171399 7307365 7439415 7047344 6966810
7186590 6916696 7083425 6977404 6890437 6856571 6698018 6641471 6580317 6757124
6868453 6721601 6431400 6590902 6468844 6625099 6506585 6471953 6497823 6380039
6126419 6116471 6094918 6071397 6051148 5992376 6088266 6069963 5914736 6031698
5748671""".split()
)
assert len(set(ids)) == len(ids) == 127
digest = sha256()


def text(a):
    return " ".join(" ".join(a.itertext()).split())


def read(i, ext):
    n = f"PMC{i}.1.{ext}"
    if Path(n).exists():
        return Path(n).read_bytes()
    return urlopen(
        f"https://pmc-oa-opendata.s3.amazonaws.com/PMC{i}.1/{n}", timeout=50
    ).read()


hits = {}
for i in ids:
    b = read(i, "xml")
    digest.update(sha256(b).digest())
    t = ET.fromstring(b)
    for a in t.iter("table-wrap"):
        for row in a.iter("tr"):
            s = text(row)
            if not re.search(r"0001017|0061276", s):
                continue
            values = re.findall(r"\b0\.(?:912|966)\b", s)
            if values:
                key = (
                    i,
                    a.get("id"),
                    tuple(x for x in ["0001017", "0061276"] if x in s),
                    tuple(values),
                )
                hits[key] = hits.get(key, 0) + 1
    if i == "8464305":
        table = t.find('.//table-wrap[@id="t0001"]')
        rr = [
            row for row in table.iter("tr") if re.search("0001017|0061276", text(row))
        ]
        assert [row[5].text for row in rr] == ["0.871", "0.912"]
        assert all(row[-1].find("xref").get("rid") == "cit0047" for row in rr)
        assert "29098316" in text(t.find('.//ref[@id="cit0046"]'))
        ref = text(t.find('.//ref[@id="cit0047"]'))
        assert "0000190" in ref and "Lung Cancers" in ref
        assert any(
            "0061276" in text(a) and a.find('.//xref[@rid="cit0046"]') is not None
            for a in t.iter("p")
        )
    if i == "7345955":
        assert any(
            all(
                x in text(a)
                for x in [
                    "two plasma circRNAs",
                    "0001017",
                    "0061276",
                    "0.912",
                    "plasma and tissue",
                    "0.966",
                ]
            )
            for a in t.iter("p")
            if a.find(".//table") is None
        )
print(digest.hexdigest())
for k, n in hits.items():
    print(k, n)
assert (
    digest.hexdigest()
    == "faf9411ab3f85d149bb3626efe35e8f76065e8c128bcdefe27ef7f2269f2a482"
)

import pymupdf

pdf = read("8464305", "pdf")
assert (
    sha256(pdf).hexdigest()
    == "e29ef5a7d1543a7be06de87de64277bded4a4c03a1f02d593d1e563c62ee6ecf"
)
with pymupdf.open(stream=pdf, filetype="pdf") as doc:
    s = " ".join(doc[7].get_text().split())
    assert (
        "0001017 Down Diagnosis 0.871 [47] hsa_circ_0061276 Down Diagnosis 0.912 [47]"
        in s
    )

assert len({key[0] for key in hits}) == 6 and sum(hits.values()) == 7
assert {k[0] for k in hits if len(k[2]) == 1} == {"8464305", "13097200"}

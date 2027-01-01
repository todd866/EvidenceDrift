"""Public source checks. Output counts and citation locations only."""

from pathlib import Path
from urllib.request import urlopen
from hashlib import sha256
import xml.etree.ElementTree as ET
import re
from collections import Counter

base = "https://pmc-oa-opendata.s3.amazonaws.com/"


def article(num):
    path = Path(f"refsPMC{num}.xml" if num != 3584570 else "stat12.xml")
    tag = f"PMC{num}.1"
    data = (
        path.read_bytes()
        if path.exists()
        else urlopen(base + tag + "/" + tag + ".xml", timeout=60).read()
    )
    if num == 3584570:
        assert (
            sha256(data).hexdigest()
            == "3dc2ab133c55eeb84e081312bc1345aefb06ca8e548b6c2cc1a910863013a091"
        )
    root = ET.fromstring(data)
    assert str(num) in {
        str(x.text).removeprefix("PMC") for x in root.iter("article-id")
    }
    return root


def body(p):
    return " ".join("".join(p.itertext()).lower().split())


a = article(3584570)
(m,) = [s for s in a.iter("sec") if s.findtext("title") == "Materials and methods"]
assert "fibroblast" not in body(m) and "saec" in body(m)
fig = list(a.iter("fig"))[1]
assert "fibroblast" in body(fig) and "saec" in body(fig)
print("fibroblast paragraphs", sum("fibroblast" in body(p) for p in a.iter("p")))
frame = [
    3522038,
    3779518,
    3833984,
    4005604,
    4012137,
    4049715,
    4395223,
    4454300,
    4501639,
    4520517,
    4752390,
    5056588,
    5059879,
    5101914,
    5104306,
    5129977,
    5216946,
    5348410,
    5598753,
    5599006,
    5638859,
    5790310,
    5896309,
    5943473,
    6034936,
    6196002,
    6220112,
    6247616,
    6335772,
    6393075,
    6412564,
    6658171,
    6678292,
    6778891,
    6849382,
    6880098,
    6886548,
    7073287,
    7139345,
    7342572,
    7408343,
    7536356,
    7553780,
    8246628,
    8665945,
    8684378,
    8826694,
    8889620,
    8987009,
    9007885,
    9077302,
    9293618,
    9441070,
    9630378,
    9710269,
    9719946,
    9760577,
    9790759,
    9922479,
    9999569,
    9999585,
    10067795,
    10452399,
    10473877,
    10626249,
    10637576,
    11074523,
    11113064,
    11172677,
    11388144,
    11395452,
    11515941,
    11726739,
    11912801,
    11936871,
    11947124,
    12006323,
    12030007,
    12142259,
    12279029,
    12841271,
    13457192,
    13534016,
    13546548,
]
ref = re.compile(
    r"10\.3892/ijo\.2011\.1273|22134829|simvastatin inhibits cancer cell growth by inducing"
)
counts = Counter()
for num in frame:
    root = article(num)
    ids = {x.get("id") for x in root.iter("ref") if ref.search(body(x))}
    assert ids and None not in ids
    pars = [
        body(p)
        for p in root.iter("p")
        if any(ids.intersection(x.get("rid", "").split()) for x in p.iter("xref"))
    ]
    counts["linked"] += bool(pars)
    for term in ("airway", "fibroblast", "healthy cells", "fragmentation"):
        counts[term] += any(term in p for p in pars)
    both = sum("airway" in p and "fibroblast" in p for p in pars)
    if both:
        print(num, sorted(ids), both)
    if num == 3522038:
        assert ids == {"B6"} and both == 2
    if num == 9922479:
        assert ids == {"R40"} and any("healthy cells" in p for p in pars)
print(len(frame), counts)

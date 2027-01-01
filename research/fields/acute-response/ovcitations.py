"""Run beside ovsplit.py. Pinned open-archive search frame, aggregate output."""

import re
from collections import Counter
from pathlib import Path
from urllib.request import urlopen
from xml.etree import ElementTree as ET
from ovsplit import d, f, cohort

v, _ = cohort("FFPE_Pilot_clinical")
counts = Counter((r[4], r[3]) for g in (d, f, v) for r in g.values())
print(counts)
print("all IDs", len(d.keys() | f.keys() | v.keys()))
print(
    "primary, no prior neoadjuvant flag",
    len(
        {
            k
            for g in (d, f, v)
            for k, r in g.items()
            if r[4] == "Primary" and r[3] == "no"
        }
    ),
)
frame = [
    10760962,
    10823642,
    10870420,
    11291745,
    11354793,
    11425777,
    11513839,
    11535537,
    11584810,
    11762732,
    11781352,
    11782144,
    11891659,
    11944880,
    11968987,
    12051638,
    12097005,
    12142526,
    12176028,
    12179623,
    12184169,
    12193532,
    12208723,
    12220089,
    12284440,
    12285665,
    12365760,
    12366292,
    12368186,
    12377306,
    12397317,
    12432383,
    12481993,
    12490218,
    12501051,
    12557705,
    12575244,
    12580794,
    12629816,
    12750714,
    12759074,
    12839280,
    12862186,
    12898509,
    12966806,
    13006604,
    13059640,
    13269061,
    13388988,
    13482822,
    13482947,
    13564370,
    13570607,
    13621715,
    13660344,
    13686980,
    13710149,
    13827209,
]
reference = re.compile(
    r"10\.1016/j\.cell\.2023\.07\.004|37541199|proteogenomic analysis of chemo.refractory",
    re.I,
)
terms = {
    "242": r"\b242\b",
    "panel": r"\b64[- ‐–]protein",
    "98 percent": r"\b98\s*(?:%|percent)",
    "decimal": r"(?<!\d)0?\.98\b",
}
totals = Counter()
for num in frame:
    pmc = f"PMC{num}"
    path = Path("refs" + pmc + ".xml")
    source = f"https://pmc-oa-opendata.s3.amazonaws.com/{pmc}.1/{pmc}.1.xml"
    root = ET.fromstring(
        path.read_bytes() if path.exists() else urlopen(source, timeout=60).read()
    )
    assert str(num) in {
        str(x.text).removeprefix("PMC") for x in root.iter("article-id")
    }
    refs = {
        r.get("id") for r in root.iter("ref") if reference.search("".join(r.itertext()))
    }
    assert refs and None not in refs
    linked = [
        "".join(p.itertext())
        for p in root.iter("p")
        if any(refs.intersection(x.get("rid", "").split()) for x in p.iter("xref"))
    ]
    totals["linked"] += bool(linked)
    matched = [
        name
        for name, pat in terms.items()
        if any(re.search(pat, t, re.I) for t in linked)
    ]
    if matched:
        print(pmc, matched)
    totals.update(matched)
print(len(frame), totals)

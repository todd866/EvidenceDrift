"""Frozen NCBI PMC search, 2027-01-01. Use an empty or existing XML cache as cwd."""

import urllib.request
import re, pathlib, collections
from xml.etree import ElementTree as ET

accession = re.compile(r"\bGSE250[56]5\b", re.I)
os_label = re.compile(r"\b(?:overall[ -]survival|OS)\b")
relapse = re.compile(
    r"\b(?:DRFS|DMFS|RFS|DDFS|DFS|distant (?:recurrence|relapse|metastasis)[ -]free)\b",
    re.I,
)


def read(i):
    root = ET.parse(i + ".xml")
    body = root.find("body")
    if body is None:
        return [], ""
    blocks = []
    for node in body.iter():
        if node.tag in ("p", "tr"):
            blocks.append(" ".join(" ".join(node.itertext()).split()))
    return blocks, root.findtext('.//article-id[@pub-id-type="doi"]') or ""


def screen(blocks):
    alltext = " ".join(blocks)
    hit = [v for v in blocks if accession.search(v)]
    near = [v for v in hit if os_label.search(v)]
    return (
        bool(hit),
        bool(hit and os_label.search(alltext)),
        bool(near),
        any(relapse.search(v) for v in hit),
        any("GSE25055" in v for v in hit),
        any("GSE25065" in v for v in hit),
    )


# (GSE25055 OR GSE25065) AND 2011:2026[dp], repeated with AND open access[filter]
oa = """13891305 13889511 13817136 13745573 13734259 13652229 13601616 13558723
13548247 13452108 13406783 13364675 13355633 13298358 13264094 13239323
13229660 13225780 13201692 13121808 13106758 13095739 13083393 13046611
13024449 13021716 12866045 12839064 12843558 12816081 12788691 12775187
12751829 12711693 12709816 12592366 12528086 12432416 12329548 12282736
12283511 12229025 12227054 12198494 12130730 12090602 12074843 12034199
12027272 12000357 11955843 11917065 11906352 11891708 11834492 11754264
11756422 11727790 11624195 11616228 11543279 11490888 11447220 11290069
11288355 11219631 11150209 11145138 11018633 11006795 11004657 10958228
10933292 10847378 10835298 10830889 10787499 10777569 10769187 10705160
10666338 10493393 10425650 10390819 10302730 10207800 10149754 10137141
10074103 10010318 9996877 9958363 9767959 9705306 9688868 9633300
9477743 9441960 9366134 9202509 9204893 9135729 9132940 9115856
8978268 8978671 8913497 8771530 8576363 8511026 8487479 8435784
8408988 8358026 8377385 8333778 8343771 8254081 8264286 8176163
8130057 8096792 8076324 7979803 8021195 8017297 7975701 7803557
7778555 7684949 7673503 7519164 7494065 7476842 7367932 7338551
7355265 7336455 7310042 7162501 7109260 7083332 7041173 6837873
6802086 6795899 6761977 6730536 6607224 6600230 6547724 6519238
6492458 5886127 6399320 6215649 6169589 6082578 5979962 5955141
5805410 5763304 5740711 5732731 5533795 5501792 5414335 5356650
5366898 5341190 5335706 5084341 5045360 5041995 4991412 4666837
4855670 4837395 4747411 4603999 4657228 4261057 4530341 4503992
4494912 4436509 4404582 4004621 4294344 4226711 4201705 4197225
4148546 3978487 3931724 3812150 3797090 3558433 3458056 3441237""".split()
other = """12990731 11534525 9633364 6534447 7195858 6492976 6318031 6483007 5540755 6038075 5496801 5290093 5638042 4040235 3813597 3779763 3549009""".split()
assert len(set(oa + other)) == 217 and len(oa) == 200
counts = collections.Counter()
for i in oa:
    path = pathlib.Path(i + ".xml")
    if not path.exists():
        tag = "PMC" + i + (".2" if i == "10769187" else ".1")
        with urllib.request.urlopen(
            f"https://pmc-oa-opendata.s3.amazonaws.com/{tag}/{tag}.xml", timeout=60
        ) as r:
            data = r.read()
            ET.fromstring(data)
            path.write_bytes(data)
    blocks, doi = read(i)
    assert blocks
    flags = screen(blocks)
    counts.update([j for j, b in enumerate(flags) if b])
    if flags[2]:
        print("PMC" + i, doi)
print(
    "OA, body mention, both anywhere, same block, relapse same block, 25055, 25065",
    len(oa),
    *[counts[j] for j in range(6)],
)

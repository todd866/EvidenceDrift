"""Public aggregate checks for two RISK North analyses. Standard library only."""
from hashlib import sha256
from urllib.request import urlopen
from xml.etree import ElementTree as ET
import re


def body(pmc, digest):
    url = f"https://pmc-oa-opendata.s3.amazonaws.com/PMC{pmc}.1/PMC{pmc}.1.xml"
    with urlopen(url, timeout=30) as response:
        data = response.read()
    assert sha256(data).hexdigest() == digest
    raw = "".join(ET.fromstring(data).find("body").itertext())
    return " ".join(raw.translate(str.maketrans("−–—", "---")).split())


early = body(10940821, "5aa3691b395e88e59ae871acf8d6a04453d7eecf810273bd7e6589e00ee7a2fa")
late = body(13319255, "eda8f59663aa309e003f0a9b75564af3439af6a061941fd5621229b053f47483")
for article in (early, late):
    assert all(s in article for s in ("RISK North", "2009", "2013", "2019-12-31"))
assert "1231754 (61)477 (39)" in early
assert "had received antidepressants prior were excluded" in early
assert "3.32 (95% CI 2.69-4.10" in early
paragraph = late.split("Among the 801 patients,")[1].split("Figure 1 showed")[0]
assert "22 (37%) had received treatment" in paragraph and "46 (37%) and 77" in paragraph
assert "in the 6 months preceding diagnosis" in late
assert "0-2681 (88.1%)" in late and "3-492 (11.9%)" in late and "Missing27" in late
print("Unallocated WHO status count", 801 - (681 + 92 + 27))

# x counts prior users who appear in both exposed groups.
outside = {}
for x in range(23):
    distinct = 22 + 46 - x
    max_common = min(754, 801 - distinct)
    outside[x] = 754 - max_common
    print("shared prior users, max common, min early-only", x, max_common, outside[x])
assert outside[0] == 21 and [x for x in outside if outside[x] == 0] == [21, 22]

section = late.split("Among the 801 patients,")[1].split("These findings suggest")[0]
triples = re.findall(r"(\d\.\d+)\s*[, (]+95% CI = (\d\.\d+)-(\d\.\d+)", section)
assert len(triples) == 6, triples
for lag, i, j in [(0,0,1), (30,2,4), (90,3,5)]:
    a, b = map(float, [triples[i][0], triples[j][0]])
    # Same three-level model within each lag, allowing rounding to .01.
    print(lag, triples[i], triples[j], "implied other/no SSRI", round(b/a, 4),
          "rounding range", (b-.005)/(a+.005), (b+.005)/(a-.005))

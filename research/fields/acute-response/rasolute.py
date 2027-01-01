"""Compare 32 EORTC scales in EU JCA MP-202623 v1.0. Requires PyMuPDF."""

import re
from collections import Counter
from hashlib import sha256
from urllib.request import urlopen
import pymupdf

url = "https://health.ec.europa.eu/document/download/a508743b-e642-40ad-b331-f52eaf93c614_en?filename=hta_jca_mp-202623_daraxonrasib_report_en.pdf"
data = urlopen(url, timeout=70).read()
if (
    sha256(data).hexdigest()
    != "44b14206b5ffdc2988bbf35a4aed20258df7331cc084d9c0043225e87a5a1b24"
):
    raise ValueError("JCA changed")
doc = pymupdf.open(stream=data, filetype="pdf")
text = " ".join(" ".join(p.get_text() for p in doc).split())
t = text.split("Table 37: Relative effectiveness results")[-1].split(
    "Global health status/QoL 248/"
)[1]
t = "Global health status/QoL 248/" + t.split("Health status: EQ-5D-5L")[0]
m = text.split("Table 63: Relative effectiveness results")[-1].split(
    "Global health status/QoLc "
)[1]
m = "Global health status/QoLc " + m.split("Mobilityd ")[0]
haz = re.findall(
    r"([A-Za-z/-]+) 248/(\d+)i .*? (\d+) \([\d.]+\) 252/(\d+)i .*? (\d+) \([\d.]+\) ([\d.]+) \[([\d.]+); ([\d.]+)\]",
    t,
)
val = r"[-\d.]+ \([\d.]+\)"
avg = re.findall(
    r"([A-Za-z/-]+)([cd]) (\d+) "
    + val
    + " "
    + val
    + r" (\d+) "
    + val
    + " "
    + val
    + r" ([-\d.]+) \([\d.]+\) \[([-\d.]+), ([-\d.]+)\]",
    m,
)
names = "Global health status/QoL|Physical functioning|Role functioning|Emotional functioning|Cognitive functioning|Social functioning|Fatigue|Nausea and vomiting|Pain|Dyspnoea|Insomnia|Appetite loss|Constipation|Diarrhoea|Financial difficulties|Pancreatic pain|Bloating|Digestive symptoms|Taste|Indigestion|Flatulence|Weight loss|Weakness arms and legs|Dry mouth|Hepatic symptoms|Altered bowel habit|Body image|Troubled with side-effects|Future worries|Planning of activities|Satisfaction with healthcare|Sexuality".split(
    "|"
)


def check_labels(s, labels, pattern):
    spots = [p.start() for p in re.finditer(pattern, s)]
    assert len(spots) == len(labels) == 32
    for pos, label in zip(spots, labels):
        assert s[:pos].lower().endswith(label.lower()), label


check_labels(t, names, r" 248/\d+i ")
mm = names.copy()
mm[22] = "Weakness in arms and legs"
mm[27] = "Troubled with side- effects"
mm[30] = "Healthcare satisfaction"
check_labels(
    m,
    [name + x[1] for name, x in zip(mm, avg)],
    r" 1\d\d [-\d.]+ \([\d.]+\) [-\d.]+ \([\d.]+\) 1\d\d ",
)


def direction(lo, hi, ref):
    return "lower" if float(hi) < ref else "higher" if float(lo) > ref else "overlap"


out = Counter()
for name, h, a in zip(names, haz, avg, strict=True):
    _, nc1, e1, nc2, e2, hr, lo, hi = h
    assert int(nc1) + int(e1) == 248 and int(nc2) + int(e2) == 252
    _, orient, n1, n2, delta, l, u = a
    # Orient both toward lower = less deterioration on drug.
    if orient == "c":
        l, u = -float(u), -float(l)
    status = (direction(lo, hi, 1), direction(l, u, 0))
    out[status] += 1
    print(name, hr, lo, hi, delta, n1, n2, *status)
print(out)

"""Recompute two published endpoint contrasts. Python + PyMuPDF."""
from hashlib import sha256
from math import sqrt
from pathlib import Path
import re
from urllib.request import urlopen

import pymupdf

url = "https://rest.mars-prod.its.unimelb.edu.au/server/api/core/bitstreams/544d8146-fc6a-5a86-b2bc-c73dd9b8830a/content"
cache = Path("rapreview.pdf")
data = cache.read_bytes() if cache.exists() else urlopen(url, timeout=90).read()
if sha256(data).hexdigest() != "26716de498233e8c5ed9ac0f45403ed9b2e639a6e539076e37d19bcfc0f57682":
    raise ValueError("Different review version")
doc = pymupdf.open(stream=data, filetype="pdf")
assert "Follow-up assessment points: 6, 12 and 18 months" in " ".join(doc[127].get_text().split())
for page, analysis, label in [(257, "6.1", 12), (267, "8.1", 24)]:
    text = " ".join(doc[page-1].get_text().split())
    assert text.startswith("Analysis " + analysis + ".") and f"intervention {label} months" in text
    row = text.split("Merry 2004 ")[1].split("Total (95% CI)")[0]
    n, a, s, m, b, t, weight, point, low, high = map(float, re.findall(r"-?\d+(?:\.\d+)?", row))
    df = n + m - 2
    g = (1 - 3/(4*df-1)) * (a-b) / sqrt(((n-1)*s*s + (m-1)*t*t)/df)
    se = sqrt(1/n + 1/m + g*g/(2*(n+m)))
    result = [round(x, 2) for x in (g, g-1.96*se, g+1.96*se)]
    assert weight == 100 and result == [point, low, high]
    print(analysis, "review label", label, "N", int(n+m), "g and CI", result)

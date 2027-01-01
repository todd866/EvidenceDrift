"""Audit the US recommendation against its summary and Canada's included trials."""
import hashlib
import html
import itertools
import re
import sys
import urllib.request
from pathlib import Path
from xml.etree import ElementTree as ET

base = "https://www.uspreventiveservicestaskforce.org/uspstf/"
slug = "screening-depression-suicide-risk-adults"
urls = [base + "document/final-evidence-summary/" + slug, base + "recommendation/" + slug,
        "https://pmc-oa-opendata.s3.amazonaws.com/PMC9396828.1/PMC9396828.1.xml"]
raw = ([Path(p).read_bytes() for p in sys.argv[1:]] if sys.argv[1:] else
       [urllib.request.urlopen(url, timeout=45).read() for url in urls])
u, guide, ca = raw
assert hashlib.sha256(ca).hexdigest() == "4cb796beb76149cff88ce008aea1a2cfbf827b8417ac363e507a779c2d5bf600"


def plain(b):
    return " ".join(html.unescape(re.sub("<[^>]*>", " ", b.decode())).split())


g = plain(guide)
assert "8 randomized clinical trials [RCTs] [n = 10,244]" in g and "8 RCTs [n = 2302]" in g
s = plain(u)
start = s.index("All studies 8 (10,244)")
rows = re.findall(r"(All studies|General|Older|Postpartum|Pregnant) (\d+) \(([\d,]+)\) OR,", s[start:])[:10]
assert len(rows) == 10

# AHRQ Table 8 manually mapped to evidence summary refs 15–31.
# Groups in order general, older, postpartum, pregnant.
groups = [(15, 16, 17, 18, 19, 31), (20, 21, 22, 23), (24, 25, 26, 27, 28, 30), (29,)]
cct = {24, 28, 29}
names = ["Bergus", "Jarjoura", "Rost", "Wells", "Williams", "Bijl", "Callahan",
         "van der Weele", "Whooley", "Glavin", "Leung", "MacArthur", "Morrell",
         "van der Zee", "Wickberg", "Yawn", "Kroenke"]
for i, name in enumerate(names, 15):
    assert f"{i}. {name}" in s
assert sorted(sum(groups, ())) == list(range(15, 32))
para = u.decode().split("Only 4 of the included studies")[1].split("these were considered")[0]
unscreened = set(map(int, re.findall(r'href="#citation(\d+)"', para)))
assert unscreened == {19, 25, 26, 28}
for label, k in [("prevalence", 0), ("remission", 5)]:
    block = rows[k:k+5]
    assert [r[0] for r in block] == ["All studies", "General", "Older", "Postpartum", "Pregnant"]
    counts = [int(r[1]) for r in block]
    n = [int(r[2].replace(",", "")) for r in block]
    assert counts[0] == sum(counts[1:]) == 8 and n[0] == sum(n[1:])
    choices = [itertools.combinations(group, size) for group, size in zip(groups, counts[1:])]
    mixes = [set(sum(m, ())) for m in itertools.product(*choices)]
    print(label, n, "perinatal share", sum(n[3:])/n[0], "possible rosters", len(mixes))
    for tag, subset in [("CCT", cct), ("unscreened control", unscreened)]:
        values = [len(m & subset) for m in mixes]
        print(tag, min(values), max(values))

refs = ["".join(t.itertext()) for t in ET.fromstring(ca).iter("ref")]
for i, name in enumerate(["Kronish", "Mallen", "Leung"], 46):
    entry, = [r for r in refs if r.startswith(f"{i}.{name}")]
    print("Canadian review", i, name)
    if name == "Leung":
        assert "10.1093/pubmed/fdq075" in entry and "10.1093/pubmed/fdq075" in s

# Reuse the public extraction and its internal pool-reproduction checks.
import contextlib
import io
import math
import runpy

path = Path(__file__).resolve().parents[1] / "selection" / "screenmix.py"
assert hashlib.sha256(path.read_bytes()).hexdigest() == "6ac7c2c347d24a5271afe716e8e364c1c8ec2f54559a7405e3394060da0eba2d"
with contextlib.redirect_stdout(io.StringIO()):
    prior = runpy.run_path(str(path))
ids = {name: j for j, name in enumerate(names, 15)}
prev = [(r[0], *r[4:]) for r in prior["data"]]
rem = prior["subset"]
for label, pool in [("prevalence", prev), ("remission", rem)]:
    def estimate(selection):
        return prior["pool"]([(math.log(o), (math.log(hi/lo)/3.92)**2)
                              for name, n, o, lo, hi in selection])

    result = estimate(pool)
    assert result[5] == 0
    weights = {name: (3.92/math.log(hi/lo))**2 for name, n, o, lo, hi in pool}
    print(label, result[:3])
    for tag, included in [("unscreened", unscreened), ("CCT", cct), ("shared", {25})]:
        selected = [r for r in pool if ids[r[0]] in included]
        weight = sum(weights[r[0]] for r in selected) / sum(weights.values())
        print(tag, len(selected), sum(r[1] for r in selected), round(weight, 4))
        if selected:
            print("without", tag, estimate([r for r in pool if r not in selected])[:5])
assert not any(ids[r[0]] in unscreened for r in rem)

# Does the remission reconstruction require guessing between equally sized subsets?
for stratum, (_, k, total) in zip(groups, rows[6:10]):
    candidates = [r for r in prior["figure"] if ids[r[0]] in stratum]
    hits = [tuple(r[0] for r in m) for m in itertools.combinations(candidates, int(k))
            if sum(r[1] for r in m) == int(total.replace(",", ""))]
    print("matching Fig 4 subsets", hits)
    assert hits == [tuple(r[0] for r in rem if ids[r[0]] in stratum)]

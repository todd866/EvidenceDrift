"""Check full partitions and endpoint orientations, beside tancheck.py."""

import html, re, json
from pathlib import Path
from itertools import combinations
from urllib.request import urlopen
from hashlib import sha256
from contextlib import redirect_stdout
from io import StringIO
import numpy as np

with redirect_stdout(StringIO()):
    from tancheck import rows, rr, txt, pool, read

url = "https://pmc.ncbi.nlm.nih.gov/articles/PMC6817246/"
source = (
    Path("zhaomain").read_text()
    if Path("zhaomain").exists()
    else urlopen(url, timeout=40).read().decode()
)


def clean(s):
    return " ".join(html.unescape(re.sub(r"<[^>]*>", " ", s)).split())


tables = re.findall(r"<table\b.*?</table>", source, re.S)
assert len(tables) == 2
for t, N in zip(tables, [115, 102]):
    d = {}
    for tr in re.findall(r"<tr\b.*?</tr>", t, re.S)[1:]:
        s = clean(tr)
        if "±" not in s:
            key = s
            d[s] = []
            continue
        n, m, v = re.search(r"(\d+) \([\d.]+\) ([\d.]+) ± ([\d.]+)", s).groups()
        d[key].append((int(n), int(m.replace(".", "")), int(v.replace(".", ""))))
    assert (
        sha256(json.dumps(list(d.values())).encode()).hexdigest()
        == {
            115: "8acb46147aed1c5383f1edb3ea3939744ba94ae47d8f4e57f1c8a4e17a94248e",
            102: "96d866e0c31470619560ba1ef698fbe30053d8e4397fa090648d3f3a443d6ab9",
        }[N]
    )
    totals = {
        k: sum(n * m for n, m, _ in L)
        for k, L in d.items()
        if sum(n for n, m, _ in L) == N
    }
    # A rounded group mean allows half a hundredth per member.
    bad = [(a, b) for a, b in combinations(totals, 2) if abs(totals[a] - totals[b]) > N]
    assert (len(totals), len(bad)) == {115: (10, 21), 102: (8, 23)}[N]
    print(N, len(totals), len(bad), totals)
assert d["Differentiation"][0] == (8, 456, 83)
assert "20.6% and 99.0%" in clean(source) and "7.27" in clean(source)
assert (7265 - 4565) ** 2 > 8 * 835**2


def compatible(n, permille):
    return [i for i in range(n + 1) if 2 * abs(1000 * i - n * permille) <= n]


for a, b in [(990, 206), (206, 990)]:
    print("TP,TN", compatible(102, a), compatible(105, b))
assert [
    compatible(n, r) for n, r in [(102, 990), (105, 206), (102, 206), (105, 990)]
] == [[101], [], [21], [104]]
z = read(11064260, "53921e278a9e17827d764b93afd77ffc83471cfdc8a30350a590fec3d5c18217")
assert any(
    "0000181" in txt(r) and [txt(x) for x in r.findall("td")][-4:-2] == ["21", "99"]
    for r in z.iter("tr")
)
# Contrast between plasma and tissue in the three exactly matched pairs.
for a, b in [(0.990, 0.206), (21 / 102, 104 / 105)]:
    print(
        "matched differences",
        np.mean([-0.088, a - 0.539, -0.307]),
        np.mean([0.137, b - 0.852, 0.192]),
    )
assert rows[8] == (101, 83, 22, 1)
for name, keep in [
    ("all", list(rows)),
    ("gastric", [i for i, r in enumerate(rr, 1) if "GC" in txt(r)]),
    ("other", [i for i, r in enumerate(rr, 1) if "Tissues" not in txt(r)]),
]:
    for alt in [rows[8], (21, 1, 104, 81), None]:
        sample = [rows[i] for i in keep if i != 8] + ([alt] if alt else [])
        est = pool(sample, 48)
        print(name, alt, np.round(est, 6))
        assert max(abs(est - pool(sample, 80))) < 0.0001

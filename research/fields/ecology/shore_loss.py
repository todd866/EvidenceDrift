"""Farasan Table 2. Compare weighting schemes and simulate removal of shoreline records."""

import sys
from hashlib import sha256
from itertools import combinations
from pathlib import Path
from statistics import mean, median
from xml.etree import ElementTree as ET

raw = Path(sys.argv[1]).read_bytes()
assert (
    sha256(raw).hexdigest()
    == "49c02fac93efca307dae7b053478313614e46f06c2a7327fa8ac983b4f44c0cc"
)
data = []
for tr in ET.fromstring(raw).findall(".//table-wrap")[1].findall(".//tr")[1:]:
    label, site, years, depth, printed = ["".join(c.itertext()).strip() for c in tr]
    if label:
        group = label
    years = int(years.replace(",", ""))
    depth = float(depth)
    rate = 1000 * depth / years
    assert abs(rate - float(printed)) <= 0.005
    data.append((group, site, years, depth, rate))


def summaries(rows):
    rates = [r[4] for r in rows]
    return (
        mean(rates),
        median(rates),
        1000 * sum(r[3] for r in rows) / sum(r[2] for r in rows),
    )


post = [r for r in data if r[0] == "Post-shore"]
main = [r for r in data if r[0] == "Peak and main shoreline"]
shore = [r for r in data if r not in post]
assert (len(post), len(main), len(shore)) == (5, 7, 10)
baseline = summaries(post)
print("group count | mean median pooled depth/time | ratios vs post")
for label, rows in [
    ("post", post),
    ("shore", shore),
    ("peak/main", main),
    ("lower", [r for r in shore if r not in main]),
    ("shore minus fastest two", sorted(shore, key=lambda r: r[4])[:-2]),
]:
    s = summaries(rows)
    print(
        label,
        len(rows),
        *(round(v, 3) for v in s),
        *(round(a / b, 3) for a, b in zip(s, baseline)),
    )
print("Number retained | subsets | mean > post | median > post | pooled > post")
for n in range(1, len(shore) + 1):
    samples = [summaries(rows) for rows in combinations(shore, n)]
    print(
        n,
        len(samples),
        *(sum(s[j] > ref for s in samples) for j, ref in enumerate(baseline)),
    )

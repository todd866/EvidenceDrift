"""Recount enamel formation windows and geographic collisions in public tables."""

import re
from collections import defaultdict
from hashlib import sha256
from html import unescape
from io import BytesIO
from math import comb
from statistics import mean, median
from subprocess import check_output

from openpyxl import load_workbook


def fetch(url):
    return check_output(["curl", "-fsSL", "--retry", "2", "--max-time", "90", url])


def table(i):
    url = "https://link.springer.com/article/10.1007/s12520-022-01640-0/tables/"
    rows = {}
    for row in re.findall(
        r"<tr\b[^>]*>(.*?)</tr>", fetch(url + str(i)).decode(), re.DOTALL
    ):
        cells = [
            " ".join(unescape(re.sub("<[^>]+>", "", x)).split())
            for x in re.findall(r"<t[dh]\b[^>]*>(.*?)</t[dh]>", row, re.DOTALL)
        ]
        if cells and ":" in cells[0]:
            key = cells[0].replace(" ", "")
            assert key not in rows
            rows[key] = cells[1:]
    assert len(rows) == 35
    return rows


def units(x):
    return round(float(x) * 1e6)


a, b = table(1), table(2)
assert a.keys() == b.keys()
raw = fetch(
    "https://static-content.springer.com/esm/art%3A10.1007%2Fs12520-022-01640-0/MediaObjects/12520_2022_1640_MOESM1_ESM.xlsx"
)
assert (
    sha256(raw).hexdigest()
    == "d0979b7946bd3130951dfde78fdb927444c4da9cbf084e4fdcc59544c6e5c69b"
)
refs = defaultdict(lambda: defaultdict(list))
for r in list(
    load_workbook(BytesIO(raw), read_only=True, data_only=True).active.values
)[1:]:
    if r[0] is not None:
        refs[r[2]][r[11], r[12]].append(units(r[6]))
assert sum(len(v) for group in refs.values() for v in group.values()) == 163
print("Reference samples, distinct coordinates")
for k, group in sorted(refs.items()):
    print(k, sum(map(len, group.values())), len(group))


def coverage(group, x, t, mode):
    if mode == "any":
        return sum(min(abs(y - x) for y in v) <= t for v in group.values())
    return sum(abs(mean(v) - x) <= t for v in group.values())


print("Site teeth ablations median-range-in-millionths")
for site in ["NS", "SKI", "SKII", "SK", "VB"]:
    keys = [
        key
        for key in a
        if key.startswith("SK") and site == "SK" or key.split(":")[0] == site
    ]
    spans = [units(b[k][2].split("–")[1]) - units(b[k][2].split("–")[0]) for k in keys]
    print(site, len(keys), sum(int(b[k][0]) for k in keys), median(spans))
    if site == "SK":
        windows = [list(map(float, a[k][2].split("–"))) for k in keys]
        print(
            "Skateholm min start, max end, median duration, end by age seven",
            min(x for x, y in windows),
            max(y for x, y in windows),
            median(y - x for x, y in windows),
            sum(y <= 7 for x, y in windows),
        )
    if site in ("SKI", "SKII"):
        continue
    print(
        "Mode tolerance | Skåne Gotland both neither | expected both with equal coordinate draws"
    )
    for mode in ("any", "mean"):
        for t in (50, 100, 200):
            counts = [0] * 4
            expected = 0
            groups = [refs["Skåne"], refs["Gotland"]]
            size = min(map(len, groups))
            for k in keys:
                matches = [coverage(g, units(b[k][1]), t, mode) for g in groups]
                left, right = map(bool, matches)
                for i, v in enumerate(
                    (left, right, left and right, not (left or right))
                ):
                    counts[i] += v
                p, q = [
                    1 - comb(len(g) - m, size) / comb(len(g), size)
                    for g, m in zip(groups, matches)
                ]
                expected += p * q
            print(mode, t, *counts, f"{expected:.2f}")

# Probability that no diagnostic signal is observed in an illustrative
# independent sample. Non-travellers have baseline inclusion weight 1.
print(
    "Hypothetical half travellers | relative inclusion, detection, n, probability of zero"
)
for weight in (1, 0.25, 0):
    for detect in (1, 0.2, 0):
        for size in (11, 39):
            print(
                weight,
                detect,
                size,
                f"{(1 - weight / (1 + weight) * detect) ** size:.6g}",
            )

from hashlib import sha256
from zipfile import ZipFile
from pathlib import Path
from sys import argv
from collections import Counter
import xml.etree.ElementTree as ET

f = Path(argv[1])
assert (
    sha256(f.read_bytes()).hexdigest()
    == "ebece8265c8d98d9cf6f47db5bf33bef9250f1020c58e67909ad0dcd06e45a9c"
)
z = ZipFile(f)
strings = ["".join(s.itertext()) for s in ET.fromstring(z.read("xl/sharedStrings.xml"))]


def read(i):
    for row in ET.fromstring(z.read(f"xl/worksheets/sheet{i}.xml")).findall(
        ".//{*}row"
    ):
        out = {}
        for cell in row.findall("{*}c"):
            v = cell.findtext("{*}v")
            if v is not None:
                out[cell.get("r").rstrip("0123456789")] = (
                    strings[int(v)] if cell.get("t") == "s" else v
                )
        if out:
            yield out


from collections import defaultdict
from statistics import mean
from itertools import pairwise

h, *rows = read(2)
assert len(rows) == len(set(r["A"] for r in rows)) == 568
visits = ["FU", "GB", "GI", "GP"]
for flag, col, visit in zip(["FT", "GA", "GH", "GO"], visits, ["6M", "1Y", "3Y", "5Y"]):
    assert h[col] == visit + "_swallowing_change" and h[flag] == visit + "_HN35"
    assert all(r[flag] in ("0", "1") and (r[flag] == "1") == (col in r) for r in rows)


def score(r, k):
    t = float(r[k]) * 12 / 100
    assert abs(t - round(t)) < 1e-7
    return round(t)


def moves(g, a, b):
    return Counter(score(r, b) - score(r, a) for r in g)


def summary(m):
    return [
        sum(v for k, v in m.items() if k < 0),
        m[0],
        sum(v for k, v in m.items() if k > 0),
    ]


def max_up(g):
    # Match the smallest remaining year-one value to the next larger year-three value.
    x = sorted(score(r, "GB") for r in g)
    y = sorted(score(r, "GI") for r in g)
    wins = 0
    for val in y:
        if x[wins] < val:
            wins += 1
    # For any cut, every increase either starts below it or ends above it.
    bound = min(sum(v < k for v in x) + sum(v > k for v in y) for k in set(x + y))
    assert wins == bound
    return wins


def grouped(g, cols):
    bins = defaultdict(list)
    for r in g:
        bins[tuple(r[c] for c in cols)].append(r)
    return sum(max_up(v) for v in bins.values())


paired = [r for r in rows if "GI" in r]
assert len(paired) == 367 and all("GB" in r for r in paired)
assert all(float(r["GB"]) >= float(r["GI"]) for r in paired)
assert all((r.get("EF") is None) == ("EX" not in r) for r in rows)
assert all(
    abs(float(r["EX"]) - float(r["EF"]) - float(r["GP"])) < 1e-6
    for r in rows
    if "EX" in r
)
common = [r for r in rows if all(k in r for k in visits)]
for g in [paired, common]:
    for a, b in pairwise(visits):
        take = [r for r in g if a in r and b in r]
        m = moves(take, a, b)
        print(
            len(g),
            a,
            b,
            len(take),
            summary(m),
            sum(abs(k) * v for k, v in m.items()),
            abs(sum(k * v for k, v in m.items())),
        )
    print("maximum increases within arm and centre", grouped(g, ["C", "B"]))
print("holding baseline too", grouped(common, ["C", "B", "EF"]))
for a in "12":
    g = [r for r in paired if r["C"] == a]
    print(
        a,
        len(g),
        moves(g, "GB", "GI"),
        sum(r["GB"] == r["GI"] for r in g),
        [mean(float(r[k]) for r in g) for k in ["GB", "GI"]],
    )
    print(
        "all year-three changes below or equal to year one by centre",
        Counter(r["B"] for r in g),
    )
    print(
        "without year five", summary(moves([r for r in g if "GP" not in r], "GB", "GI"))
    )
for k, l in [("FW", "GD"), ("FX", "GE"), ("FY", "GF"), ("FZ", "GG")]:
    take = [r for r in paired if k in r and l in r]
    print(
        h[k],
        len(take),
        summary(Counter(round(float(r[l]) - float(r[k]), 5) for r in take)),
    )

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


from math import ceil

h, *rows = read(2)
dictionary = {r.get("A"): r.get("B") for r in read(1)}
assert h["DI"] == "b_global" and "at baseline" in dictionary[h["DI"]]
assert len(rows) == len(set(r["A"] for r in rows)) == 568
assert all(
    ("DI" in r) == (r["GJ"] == "1") and ("GG" in r) == (r["GC"] == "1") for r in rows
)


# Exact units of one sixtieth point, allowing one-decimal rounding in S13.
def units(s):
    v = float(s) * 60
    assert abs(v - round(v)) < 1e-6
    return round(v)


for arm, n, reported, sd in [("1", 221, 740, 191), ("2", 230, 765, 190)]:
    g = [r for r in rows if r["C"] == arm]
    assert len(g) == (285 if arm == "1" else 283)
    mu = reported * 6 - 3
    upper_sd = sd * 6 + 3
    for label, sub in [
        ("released", [r for r in g if "DI" in r]),
        ("also3y", [r for r in g if "DI" in r and "GG" in r]),
    ]:
        v = sorted(units(r["DI"]) for r in sub)
        assert 0 <= min(v) <= max(v) <= 6000
        missing = n - len(v)
        ceiling = sum(v) + 6000 * missing
        assert ceiling < mu * n
        print(
            arm,
            label,
            len(v),
            sum(v),
            "ceiling",
            ceiling / (60 * n),
            "required mean of remainder",
            (mu * n - sum(v)) / (60 * missing),
        )
        if label == "also3y":
            continue
        for drop in range(len(v) + 1):
            kept = v[drop:]
            if sum(kept) + (missing + drop) * 6000 >= mu * n:
                print("minimum replacements from mean", drop)
                break
        # Squared distance from a fixed centre bounds overlap without
        # needing to estimate any unreported scores. Use population SD
        # for the most generous bound, even if S13 used sample SD.
        centre = 5377 if arm == "1" else 5420
        assert centre >= max(max(v), mu + 6)
        budget = n * ((centre - mu) ** 2 + upper_sd**2)
        costs = sorted((centre - x) ** 2 for x in v)
        for drop in range(1, len(v) + 1):
            if sum(costs[: len(v) - drop]) <= budget:
                assert sum(costs[: len(v) - drop + 1]) > budget
                print(
                    "minimum excluded by necessary moment test",
                    drop,
                    "cost of one extra",
                    sum(costs[: len(v) - drop + 1]),
                    "budget",
                    budget,
                )
                break
        else:
            raise AssertionError
fields = [
    ("DA", "DP", "GD", "GK"),
    ("DD", "DS", "GE", "GL"),
    ("DG", "DV", "GF", "GM"),
    ("DI", "DX", "GG", "GN"),
]


def outside(x):
    return x < -1e-6 or x > 100.000001


count = Counter()
for b, end, d3, d5 in fields:
    name = h[b][2:]
    assert [h[k] for k in (b, end, d3, d5)] == [
        "b_" + name,
        "5Y_" + name,
        "3Y_" + name + "_change",
        "5Y_" + name + "_change",
    ]
    common = [r for r in rows if b in r and d3 in r]
    assert len(common) == 229 and all("DI" in r and "GG" in r for r in common)
    for r in rows:
        if b in r:
            assert abs(float(r[b]) + float(r[d5]) - float(r[end])) < 1e-6
            assert not outside(float(r[end]))
    for r in common:
        count[r["A"]] += outside(float(r[b]) + float(r[d3]))
    print(
        name,
        "invalid plus, minus, both",
        *[
            sum(
                all(outside(float(r[b]) + sign * float(r[d3])) for sign in signs)
                for r in common
            )
            for signs in [(1,), (-1,), (1, -1)]
        ],
    )
print("people with any invalid sum", sum(v > 0 for v in count.values()))

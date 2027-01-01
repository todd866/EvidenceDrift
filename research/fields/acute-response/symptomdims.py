"""TBCRC049. Public aggregate audit, Python with SciPy."""

from collections import Counter, defaultdict
from statistics import mean
from string import ascii_uppercase

from hashlib import sha256
from io import BytesIO
from urllib.request import urlopen
from xml.etree import ElementTree as ET
from zipfile import ZipFile

base = "https://pmc-oa-opendata.s3.amazonaws.com/PMC13035468.1/"
with urlopen(base + "43018_2026_1120_MOESM3_ESM.zip", timeout=60) as r:
    data = r.read()
assert (
    sha256(data).hexdigest()
    == "9320981e935ed05f8f28398d10738a810ba18ea88983542c497df5855efb4861"
)
archive = ZipFile(BytesIO(data))


def workbook(fig):
    (name,) = [n for n in archive.namelist() if "Fig " + fig in n]
    return ZipFile(BytesIO(archive.read(name)))


def cells(book, idx):
    strings = [
        "".join(e.itertext()) for e in ET.fromstring(book.read("xl/sharedStrings.xml"))
    ]
    root = ET.fromstring(book.read(f"xl/worksheets/sheet{idx}.xml"))
    return {
        c.get("r"): strings[int(v.text)] if c.get("t") == "s" else v.text
        for c in root.findall(".//{*}c")
        for v in c.findall("{*}v")
        if v.text
    }


def chart(book, idx, formula, columns, row):
    root = ET.fromstring(book.read("xl/charts/chart1.xml"))
    (series,) = root.findall(".//{*}numRef")
    assert series.findtext("{*}f") == formula
    cached = sorted(float(e.text) for e in series.findall(".//{*}v") if e.text)
    grid = cells(book, idx)
    values = {
        c: float(grid[c + row])
        for c in columns
        if grid.get(c + row, "").lstrip("-").isdigit()
    }
    assert sorted(values.values()) == cached
    return values


book = workbook("5B")
grid = cells(book, 1)
bars = chart(book, 2, "'MDASI baseline, lowest score'!$B$5:$N$5", "BCDEFGHIJKLMN", "5")
rows = defaultdict(list)
labels = list(ascii_uppercase[4:]) + ["A" + c for c in "CDEFGH"]
missing = 0
for i in range(2, 131):

    def value(c):
        return grid.get(c + str(i))

    t = value("B")
    day = 999 if t == "End of Study" else int(t.split()[1])
    x = [int(value(c)) if value(c) is not None else None for c in labels]
    missing += x.count(None)

    def total(v):
        return sum(z for z in v if z is not None)

    a, b = total(x[:22]), total(x[22:])
    assert (a, b) == (int(value("AA")), int(value("AI")))
    assert all(z is None or 0 <= z <= 10 for z in x)
    rows[value("A")].append((day, (a, b, a + b), x))
assert missing == 1 and len(rows) == 17
assert all([r[0] for r in v] == sorted(set(r[0] for r in v)) for v in rows.values())
baseline = [v for v in rows.values() if v[0][0] == 1]
paired = [v for v in baseline if len(v) > 1]
assert (len(baseline), len(paired)) == (15, 13)


def analyse(group):
    for j, name in enumerate(["symptom", "interference", "combined"]):
        for vs in (baseline, group):
            z = [v[0][1][j] for v in vs]
            print(name, "baseline n,mean,min,max", len(z), mean(z), min(z), max(z))
        for label, fn in [
            ("first", lambda v: v[0]),
            ("best", min),
            ("average", mean),
            ("last", lambda v: v[-1]),
        ]:
            changes = [fn([r[1][j] for r in v[1:]]) - v[0][1][j] for v in group]
            print(
                name,
                label,
                "benefit, improved, worse",
                round(-mean(changes), 4),
                sum(x < 0 for x in changes),
                sum(x > 0 for x in changes),
            )
            if label == "best":
                print(
                    "bar overlap",
                    sum((Counter(changes) & Counter(bars.values())).values()),
                )
        if j == 1:
            continue
        gains = []
        for v in group:
            best = min(r[1][j] for r in v[1:])
            if best >= v[0][1][j]:
                continue
            # Minimise the count of worsened items over ties for best visit.
            n = 22 if j == 0 else 28
            worse = min(
                sum(
                    a > b
                    for a, b in zip(r[2][:n], v[0][2][:n])
                    if a is not None and b is not None
                )
                for r in v[1:]
                if r[1][j] == best
            )
            gains.append(worse)
        print(
            name,
            "improvers with >=1, >=3, >=5 worsened items",
            *[sum(x >= k for x in gains) for k in (1, 3, 5)],
        )


analyse(paired)
complete = [[r for r in v if None not in r[2]] for v in paired]
assert all(len(v) > 1 and v[0][0] == 1 for v in complete)
print("Dropping the incomplete visit")
analyse(complete)

# At a fixed best visit, let every item weight range independently from
# 1 to R. Require the result to hold for every tie for that person's best.
for group in (paired, complete):
    ratios = []
    for v in group:
        best = min(r[1][0] for r in v[1:])
        if best >= v[0][1][0]:
            continue
        thresholds = []
        for r in v[1:]:
            if r[1][0] != best:
                continue
            assert None not in r[2][:22] and None not in v[0][2][:22]
            diff = [a - b for a, b in zip(r[2][:22], v[0][2][:22])]
            loss = sum(max(0, d) for d in diff)
            gain = sum(max(0, -d) for d in diff)
            thresholds.append(gain / loss if loss else float("inf"))
        ratios.append(max(thresholds))
    print(
        "strict reversals possible for R=1,1.5,2,3,5",
        *[sum(x < R for x in ratios) for R in [1, 1.5, 2, 3, 5]],
    )

# One fixed profile for all visits of each person. Exclude incomplete form.
from scipy.optimize import linprog

for R in (1, 1.5, 2, 3, 5):
    count = 0
    for v in complete:
        if min(r[1][0] for r in v[1:]) >= v[0][1][0]:
            continue
        delta = [[a - b for a, b in zip(r[2][:22], v[0][2][:22])] for r in v[1:]]
        # Maximise the smallest weighted deterioration over all follow-ups.
        ans = linprog(
            [0] * 22 + [-1],
            A_ub=[[-x for x in row] + [1] for row in delta],
            b_ub=[0] * len(delta),
            bounds=[(1, R)] * 22 + [(None, None)],
        )
        assert ans.success
        if -ans.fun > 1e-7:
            weights = [round(x * 1000000) for x in ans.x[:-1]]
            assert all(1000000 <= w <= R * 1000000 for w in weights)
            assert all(sum(w * x for w, x in zip(weights, row)) > 0 for row in delta)
            count += 1
    print("all complete visits worse under one profile per person", R, count)

# Can a single profile reverse several improvers simultaneously?
from itertools import combinations


def common(R):
    candidates = []
    for v in complete:
        if min(r[1][0] for r in v[1:]) >= v[0][1][0]:
            continue
        delta = [[a - b for a, b in zip(r[2][:22], v[0][2][:22])] for r in v[1:]]
        if all(sum(max(x, 0) * R + min(x, 0) for x in row) > 0 for row in delta):
            candidates.append(delta)
    for n in range(len(candidates), 0, -1):
        for group in combinations(candidates, n):
            mat = [row for d in group for row in d]
            result = linprog(
                [0] * 22 + [-1],
                A_ub=[[-x for x in row] + [1] for row in mat],
                b_ub=[0] * len(mat),
                bounds=[(1, R)] * 22 + [(None, None)],
            )
            assert result.success
            if -result.fun > 1e-7:
                w = [round(x * 1000000) for x in result.x[:-1]]
                assert all(1000000 <= z <= R * 1000000 for z in w)
                assert min(sum(a * b for a, b in zip(w, row)) for row in mat) > 0
                return n
    return 0


print("common weights", [common(R) for R in (1, 1.5, 2, 3, 5)])

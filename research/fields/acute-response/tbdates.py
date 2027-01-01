"""Audit the dates behind TBCRC049's paired outcomes. Print aggregates only."""

import contextlib, io, re
from collections import Counter, defaultdict
from itertools import combinations

with contextlib.redirect_stdout(io.StringIO()):
    import tbstate as t

a, b = t.a, t.b
root = t.ET.fromstring(t.workbook("5A").read("xl/worksheets/sheet1.xml"))
masters = {}
refs = {}
for node in root.findall(".//{*}c"):
    cell = node.get("r")
    if (
        not re.fullmatch("[I-Y][0-9]+", cell)
        or not 3 <= int(cell[1:]) <= 29
        or cell not in a
    ):
        continue
    f = node.find("{*}f")
    assert f is not None
    if f.text:
        m = re.fullmatch(r"SUM\(D(\d+):H\1\)", f.text)
        assert m
        i = int(m[1])
        if f.get("si") is not None:
            masters[f.get("si")] = (cell, i)
    else:
        source, j = masters[f.get("si")]
        assert source[0] == cell[0]
        i = j + int(cell[1:]) - int(source[1:])
    assert sum(int(a[x + str(i)]) for x in "DEFGH") == int(a[cell])
    refs[cell] = i
complete = {
    r for r in range(3, 129) if all(a.get(x + str(r), "").isdigit() for x in "DEFGH")
}
dated = {i for i in complete if a.get("C" + str(i))}
used = set(refs.values())
assert len(complete) == 124 and len(used) == len(refs) == 122 and used <= complete
assert len(dated - used) == len(used - dated) == 2
print(
    "complete, dated, used, used and dated",
    len(complete),
    len(dated),
    len(used),
    len(used & dated),
)
dates = {(b["A" + str(r)], b["B" + str(r)]): b.get("D" + str(r)) for r in range(2, 131)}
panel = defaultdict(dict)
counts = Counter()
for c, i in refs.items():
    p, k = a[c[0] + "2"], a["B" + c[1:]]
    if (p, k) not in t.md:
        continue
    d, e = a.get("C" + str(i)), dates[p, k]
    kind = (
        "missing"
        if not d or not e
        else (
            "same"
            if d == e
            else (
                "other cycle"
                if any(pp == p and dd == d for (pp, kk), dd in dates.items())
                else "different"
            )
        )
    )
    counts[kind] += 1
    row = t.md[p, k]
    if "" in row:
        continue
    assert k not in panel[p]
    panel[p][k] = (kind == "same", (int(a[c]), -int(row[-2]), -int(row[-1])))
print(counts)
assert counts == {"same": 81, "missing": 4, "other cycle": 8, "different": 6}


def metrics(rows):
    frontier = sum(
        not any(all(x >= y for x, y in zip(r, s)) and r != s for r in rows)
        for s in set(rows)
    )
    return (
        len(rows),
        sum(min(r) > 0 for r in rows),
        int(any(min(r) > 0 for r in rows)),
        int(tuple(map(max, zip(*rows))) in rows),
        frontier,
        sum(min(r) < 0 < max(r) for r in rows),
    )


out = []
for v in panel.values():
    if "Cycle 1" not in v or len(v) < 2:
        continue
    same, base = v.pop("Cycle 1")
    assert same
    fixed = []
    optional = []
    for ok, scores in v.values():
        (fixed if ok else optional).append(tuple(x - y for x, y in zip(scores, base)))
    assert fixed
    choices = [
        metrics(fixed + list(s))
        for j in range(len(optional) + 1)
        for s in combinations(optional, j)
    ]
    out.append(
        [
            choices[-1],
            choices[0],
            tuple(map(min, zip(*choices))),
            tuple(map(max, zip(*choices))),
        ]
    )
assert len(out) == 10
for label, group in zip(["cycle", "same day", "lower", "upper"], zip(*out)):
    print(label, tuple(map(sum, zip(*group))))

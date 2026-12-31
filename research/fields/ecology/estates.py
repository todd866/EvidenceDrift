"""Cross-check published Cape aggregates without exporting specimen records."""

import hashlib
import sys
from itertools import combinations, permutations
from pathlib import Path
from statistics import mean
from typing import NamedTuple

import openpyxl
import pymupdf


class Entry(NamedTuple):
    age: int
    err: int
    n: int
    c: int


def tenths(x):
    return round(float(x) * 10)


def robberg(path):
    assert (
        hashlib.sha256(path.read_bytes()).hexdigest()
        == "88593a53142a0d98e61cc0f28e6a6e1c62c053d2348564a8082dd2ba480bf2c1"
    )
    with pymupdf.open(path) as pdf:
        words = pdf[69].get_text("words")
    out = []
    for x, y, _, _, s, *_ in words:
        if not (390 < x < 400 and 42 < y < 215 and s.isdigit()):
            continue

        def cell(lo, hi, y=y):
            return "".join(
                t for a, b, _, _, t, *_ in words if lo < a < hi and abs(b - y) < 3
            )

        out.append(
            Entry(
                int(s),
                int(cell(419, 426)),
                tenths(cell(570, 590)),
                tenths(cell(599, 622)),
            )
        )
    assert len(out) == 6
    return sorted(out)


def matjes(path):
    assert (
        hashlib.sha256(path.read_bytes()).hexdigest()
        == "36502c78fbf0968fd7164f7f2b175c2a87503a00ca961b652e0e02ece9c6bd22"
    )
    w = openpyxl.load_workbook(path, read_only=True, data_only=True)
    metadata = {r[0]: r for r in list(w.worksheets[1].values)[2:30]}
    assert not any("Robberg" in x or "Plettenberg" in x for x in metadata)
    samples = {}
    for r in list(w.worksheets[2].values)[2:]:
        if not r[0] or not r[0].startswith("Matjes River "):
            continue
        name = r[0]
        record = metadata[name]
        assert name not in samples and r[2].startswith(record[1])
        a, e = map(int, r[8].split("±"))
        flags = (
            record[18] == "Yes",
            r[13] == "This study",
            record[2] == r[4],
            r[5] is not None and "root" in r[5],
        )
        samples[name] = (Entry(a, e, tenths(r[11]), tenths(r[10])), flags)
    assert len(samples) == 8
    w.close()
    return sorted(samples.values())


def match(r, m, k, shift=0, errors=0):
    # Positive shift moves Robberg radiocarbon ages younger relative to Matjes.
    for left in combinations(r, k):
        for right in permutations(m, k):
            pairs = list(zip(left, right))
            cost = max(
                max(0, abs(a.age - shift - b.age) - errors * (a.err + b.err))
                for a, b in pairs
            )
            yield (
                cost,
                sum(a.n - b.n for a, b in pairs),
                sum(a.c - b.c for a, b in pairs),
            )


def span(r, m, h):
    # For one injection, every pair imposes an interval on the common shift.
    for left in permutations(r, len(m)):
        limits = [
            (a.age - b.age - h * (a.err + b.err), a.age - b.age + h * (a.err + b.err))
            for a, b in zip(left, m)
        ]
        yield max(0, max(lo for lo, hi in limits) - min(hi for lo, hi in limits))


def run(r, all_m):
    focus = [(x, f) for x, f in all_m if 2000 <= x.age <= 4500]
    m = [x for x, f in focus]
    assert len(m) == 3 and all(2000 <= x.age <= 4500 for x in r)
    for group in (all_m, focus):
        print(
            "Matjes total diploid new equal accession strings known root",
            len(group),
            *(sum(v) for v in zip(*(f for x, f in group))),
        )
    for group in (r, m, [x for x, f in all_m if x.age > 4500]):
        print(
            "n age range mean N mean C",
            len(group),
            min(x.age for x in group),
            max(x.age for x in group),
            round(mean(x.n for x in group) / 10, 3),
            round(mean(x.c for x in group) / 10, 3),
        )
    print(
        "Robberg above Matjes, all 18 pairs N C both",
        *(
            sum(test(a, b) for a in r for b in m)
            for test in [
                lambda a, b: a.n > b.n,
                lambda a, b: a.c > b.c,
                lambda a, b: a.n > b.n and a.c > b.c,
            ]
        ),
    )
    for k in (1, 2, 3):
        v = list(match(r, m, k))
        print(
            "distinct pairs, assignments, min max-gap, bounds mean N gap, mean C gap",
            k,
            len(v),
            min(x[0] for x in v),
            *(
                round(f(row[i] for row in v) / (10 * k), 3)
                for i in [1, 2]
                for f in [min, max]
            ),
        )
    print("shift | minimum worst gap for 1/2/3 using centre then 2 reported errors")
    for s in (-400, -200, 0, 200, 400):
        print(
            s,
            *(
                min(x[0] for x in match(r, m, k, s, h))
                for h in [0, 2]
                for k in [1, 2, 3]
            ),
        )
    for h in (0, 2):
        scores = [
            (min(x[0] for x in match(r, m, 3, s, h)), s) for s in range(-1500, 1501)
        ]
        best = min(scores)[0]
        print("best within 500", h, min(v for v, s in scores if abs(s) <= 500))
        width = min(span(r, m, h))
        assert best == (width + 1) // 2
        print("minimum interval separation unrestricted common shift", width)
        opt = [s for v, s in scores if v == best]
        if h == 2:
            assert opt == list(range(-630, -569))
        print("best over shifts", h, best, min(opt), max(opt))
    print(
        "exact accession, exclude known root, new only, diploid only: n and mean N gap"
    )
    for select in [lambda f: f[2], lambda f: not f[3], lambda f: f[1], lambda f: f[0]]:
        kept = [x.n for x, f in focus if select(f)]
        print(len(kept), round((mean(a.n for a in r) - mean(kept)) / 10, 3))


if __name__ == "__main__":
    run(robberg(Path(sys.argv[1])), matjes(Path(sys.argv[2])))

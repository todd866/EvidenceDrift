"""Harvest timing in Braund et al., Table 1. No household records."""

from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
from statistics import median, mean
from itertools import combinations
import sys
import pymupdf
from landingpact import pact

PINS = (
    "6ec4f7b95c83dcb0ea3327669ca216ee977ef14f2058abe885fe7f29257ffd86",
    "65a3bcfec6eb7ec7ea6d55ed14edd6c312e8a214ce8bb29805b3d5fcf040ddcd",
)
PLACES = (
    "Gambell",
    "Savoonga",
    "Point Hope",
    "Wainwright",
    "Utqiaġvik",
    "Nuiqsut",
    "Kaktovik",
)
PAIRS = tuple(combinations(range(7), 2))


def read(files):
    assert [sha256(Path(p).read_bytes()).hexdigest() for p in files] == list(PINS)
    with pymupdf.open(files[1]) as d:
        assert "Gambell was not able to land a whale in 2014" in " ".join(
            d[2].get_text().split()
        )
    with pymupdf.open(files[0]) as d:
        rows = d[8].find_tables().tables[0].extract()
    cols = [rows[0].index(name) - 1 for name in PLACES]
    assert rows[15][0:2] == ["2014", ""]
    rows[15][1] = "0"
    annual = []
    for y, r in enumerate(rows[1:18], 2000):
        assert int(r[0]) == y
        assert [j for j, x in enumerate(r) if x == "-"] == ([7] if y < 2008 else [])
        v = [int(x) if x != "-" else 0 for x in r[1:-1]]
        assert sum(v) == int(r[-1])
        annual.append(v)
    assert list(map(sum, zip(*annual))) == list(map(int, rows[18][1:-1]))
    assert sum(map(sum, annual)) == int(rows[18][-1]) == 695
    return [tuple(r[j] for j in cols) for r in annual]


def classify(data, fn):
    baseline = list(map(fn, zip(*data)))
    return [tuple((x > v) - (x < v) for x, v in zip(row, baseline)) for row in data]


def directions(rows, i, j):
    return tuple(sum(r[i] == k and r[j] == -k for r in rows) for k in (1, -1))


def schedules():
    for s in combinations(PAIRS, 3):
        if len(set(sum(s, ()))) == 6:
            yield s


def score(rows):
    counts = {p: sum(directions(rows, *p)) for p in PAIRS}
    fixed = {s: sum(counts[p] for p in s) for s in schedules()}
    flex = sum(min(r.count(1), r.count(-1)) for r in rows)
    return fixed, flex


def viable(rows, d):
    from scipy.optimize import milp, LinearConstraint, Bounds
    import numpy as np

    # x selects a year and pair, y activates a pact. Intermediate defence.
    n = len(rows)
    events = [
        (t, i, j)
        for t, row in enumerate(rows)
        for i in range(7)
        for j in range(7)
        if row[i] == 1 and row[j] == -1
    ]
    eye = np.eye(len(events) + len(PAIRS), dtype=int)
    flags = eye[len(events) :]
    zero = np.zeros(len(eye), dtype=int)

    def indicator(cond):
        return sum((eye[k] for k, e in enumerate(events) if cond(*e)), zero)

    rules = []
    cap = []
    for year in range(n):
        for site in range(7):
            rules.append(indicator(lambda t, i, j: t == year and site in (i, j)))
            cap.append(1)
    for (i, j), flag in zip(PAIRS, flags):
        a = indicator(lambda t, u, v: (u, v) == (i, j))
        b = indicator(lambda t, u, v: (u, v) == (j, i))
        rules.append(a + b - n * flag)
        cap.append(0)
        for x, y in [(a, b), (b, a)]:
            rules.extend(
                [
                    flag - x,
                    (d.denominator - d.numerator) * n * flag
                    - d.numerator * (2 * x + y),
                ]
            )
            cap.extend([0, 0])
    objective = indicator(lambda *e: True)
    result = milp(
        -objective,
        integrality=1,
        bounds=Bounds(0, 1),
        constraints=LinearConstraint(np.array(rules), -np.inf, cap),
        options={"mip_rel_gap": 0.0},
    )
    assert result.success
    solution = np.rint(result.x).astype(int)
    assert np.all(np.array(rules) @ solution <= cap)
    chosen = [event for event, yes in zip(events, solution) if yes]
    assert len(chosen) == round(-result.fun)
    assert len(set((t, v) for t, i, j in chosen for v in [i, j])) == 2 * len(chosen)
    for i, j in PAIRS:
        a = sum((u, v) == (i, j) for t, u, v in chosen)
        b = sum((u, v) == (j, i) for t, u, v in chosen)
        if a + b:
            assert min(a, b) > 0 and pact(2, F(a, a + b), F(a + b, n), d)[0]
    eligible = {}
    for p in PAIRS:
        a, b = directions(rows, *p)
        eligible[p] = (
            a + b if min(a, b) and pact(2, F(a, a + b), F(a + b, n), d)[0] else 0
        )
    return max(sum(eligible[p] for p in s) for s in schedules()), len(chosen)


def summary(data, fn):
    rows = classify(data, fn)
    counts = [directions(rows, *p) for p in PAIRS]
    active = [(a, b) for a, b in counts if min(a, b) > 0]
    print(
        fn.__name__,
        "high low tied",
        *[sum(r.count(x) for r in rows) for x in [1, -1, 0]],
    )
    print("matches by year", *[min(r.count(1), r.count(-1)) for r in rows])
    fixed, flex = score(rows)
    print(
        "fixed min, average, max, flexible",
        min(fixed.values()),
        round(mean(fixed.values()), 3),
        max(fixed.values()),
        flex,
    )
    print(
        "pair counts, by less and more frequent direction",
        sorted(tuple(sorted(p)) for p in counts),
    )
    print(
        "bidirectional, sustained at raid payoffs 6, 2, -1",
        len(active),
        *[
            sum(pact(r, F(a, a + b), F(a + b, len(rows)))[0] for a, b in active)
            for r in [6, 2, -1]
        ],
    )
    for d in (F(1, 2), F(2, 3), F(3, 4), F(4, 5), F(9, 10)):
        print("discount, sustainable fixed, sustainable flexible", d, *viable(rows, d))
    ranges = []
    for k in range(len(data)):
        f, z = score(classify(data[:k] + data[k + 1 :], fn))
        ranges.append(z - max(f.values()))
    print("flex minus best fixed, delete one year", min(ranges), max(ranges))
    baseline = list(map(fn, zip(*data[:8])))
    test = [tuple((x > v) - (x < v) for x, v in zip(row, baseline)) for row in data[8:]]
    train, _ = score(classify(data[:8], fn))
    choices = [s for s in train if train[s] == max(train.values())]
    held, capacity = score(test)
    vals = [held[s] for s in choices]
    print(
        "training ties, later min and max, later best, flexible, later average",
        len(vals),
        min(vals),
        max(vals),
        max(held.values()),
        capacity,
        round(mean(held.values()), 3),
    )


if __name__ == "__main__":
    data = read(sys.argv[1:])
    print("seven total", sum(map(sum, data)))
    for fn in (median, mean):
        summary(data, fn)

    for i, j in PAIRS:
        rows = classify(data, median)
        if sum(directions(rows, i, j)) >= 5:
            print(
                "over four",
                PLACES[i],
                PLACES[j],
                [2000 + t for t, r in enumerate(rows) if r[i] * r[j] == -1],
            )
    for gap in (0, F(1, 4), F(1, 2), F(3, 4), 1):
        centres = [F(sum(col), len(data)) for col in zip(*data)]
        rows = [
            tuple((x - m > gap) - (m - x > gap) for x, m in zip(row, centres))
            for row in data
        ]
        fixed, flex = score(rows)
        print(
            "mean tolerance, neutral, fixed, flexible, sustained fixed and flexible",
            gap,
            sum(r.count(0) for r in rows),
            max(fixed.values()),
            flex,
            *viable(rows, F(3, 4)),
        )

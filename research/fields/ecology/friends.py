"""Aggregate overlap and crossed comparisons. No individual output."""

import csv
import sys
from collections import Counter
from io import StringIO
from itertools import combinations, product
from pathlib import Path
from urllib.request import urlopen

PIN = "72657c1ba1aea412c71ad3035258bc3db453bead"
BASE = f"https://raw.githubusercontent.com/danielRedhead/coalition-conflict-status/{PIN}/1-inputs/networks/"


def matrix(name, root=None):
    if root is None:
        with urlopen(BASE + name, timeout=45) as src:
            data = src.read().decode()
    else:
        data = (Path(root) / name).read_text()
    head, *rows = csv.reader(StringIO(data))
    ids = head[1:]
    assert ids == [row[0] for row in rows] and len(set(ids)) == len(ids)
    assert all(len(row) == len(head) and set(row[1:]) <= {"0", "1"} for row in rows)
    return set(ids), {
        (row[0], j)
        for row in rows
        for j, v in zip(ids, row[1:], strict=True)
        if v == "1" and row[0] != j
    }


def wave(year, root):
    village = 2 if year == 2008 else 1
    a, b, k = [
        matrix(f"village-{village}-{kind}-{year}.csv", root)
        for kind in ("allies", "cooperation", "kinship")
    ]
    assert a[0] == b[0] == k[0]
    return a[0], a[1], b[1], k[1] | {(j, i) for i, j in k[1]}


def crosses(eligible, before, after):
    # For each pair of nominators, find two possible helpers they
    # nominated in opposite ways. All four ties must be eligible.
    pool = sorted({i for i, j in eligible})
    choices = {i: {j for x, j in eligible if x == i} for i in pool}
    counts = Counter()
    by_person = Counter()
    for i, j in combinations(pool, 2):
        shared = choices[i] & choices[j]
        left = [x for x in shared if (i, x) in before and (j, x) not in before]
        right = [x for x in shared if (j, x) in before and (i, x) not in before]
        for x, y in product(left, right):
            aligned = ((i, x) in after) + ((j, y) in after)
            crossed = ((i, y) in after) + ((j, x) in after)
            counts[aligned, crossed] += 1
            for z in (i, j, x, y):
                by_person[z] += aligned - crossed
    return counts, by_person


def audit(roster, kin, before, prior, after, active=False):
    senders = roster
    if active:
        for network in (before, prior, after):
            senders = senders & {i for i, j in network}
    eligible = {(i, j) for i in senders for j in roster if i != j} - kin - prior
    a, b = eligible & before, eligible - before
    counts, influence = crosses(eligible, before, after)
    n = counts.total()
    yes = sum(i * v for (i, j), v in counts.items())
    no = sum(j * v for (i, j), v in counts.items())
    delta = [yes - no - influence[x] for x in roster]
    return (
        len(senders),
        len(a & after),
        len(a),
        len(b & after),
        len(b),
        n,
        yes,
        no,
        counts[2, 0],
        counts[0, 2],
        min(delta),
        max(delta),
    )


def report(root=None):
    data = {year: wave(year, root) for year in (2008, 2009, 2014, 2017)}
    print(
        "year roster support cooperation close-kin both both-outside-kin support-outside-kin"
    )
    for year, (r, a, b, k) in data.items():
        print(
            year,
            len(r),
            len(a),
            len(b),
            len(k),
            len(a & b),
            len((a & b) - k),
            len(a - k),
        )
    print(
        "start end direction active-only senders later-with total-with later-without total-without blocks aligned crossed full-align full-cross drop-one-delta-min max"
    )
    for start, end in [(2009, 2014), (2014, 2017), (2009, 2017)]:
        r, a, b, k = data[start]
        s, c, d, l = data[end]
        for label, x, y, z in [("work-support", b, a, c), ("support-work", a, b, d)]:
            for active in (False, True):
                print(start, end, label, active, *audit(r & s, k | l, x, y, z, active))

    for active, reciprocal in product((False, True), ("none", "outcome", "either")):
        bridge(data, active, reciprocal)


def bridge(data, active=False, reciprocal="none"):
    r, a, b, k = data[2009]
    s, c, d, l = data[2014]
    t, e, f, m = data[2017]
    people = r & s & t
    senders = people
    if active:
        for net in (a, b, c, d, e, f):
            senders = senders & {i for i, j in net}
    all_pairs = {(i, j) for i in senders for j in people if i != j} - k - l - m
    print(
        "panel active, exclude reverse, roster, senders, pairs",
        active,
        reciprocal,
        len(people),
        len(senders),
        len(all_pairs),
    )
    for label, x, y, z in [("work", b, d, f), ("support", a, c, e)]:
        print(
            label,
            "000 to 111",
            *(
                sum((i in x, i in y, i in z) == p for i in all_pairs)
                for p in product((False, True), repeat=3)
            ),
        )
    for label, x, y, z, w, v in [
        ("work-support", b, d, a, c, e),
        ("support-work", a, c, b, d, f),
    ]:
        possible = all_pairs - z - w
        if reciprocal == "outcome":
            possible -= {(j, i) for i, j in z | w}
        if reciprocal == "either":
            possible -= {(j, i) for i, j in z | w | y | x}
        print(
            label,
            "baseline outcome absent twice, nominated at end / possible by predictor 00 01 10 11",
        )
        for p in product((False, True), repeat=2):
            subset = {i for i in possible if (i in x, i in y) == p}
            print(*map(int, p), len(subset & v), len(subset))
        print("crossed 2009 prediction after two absences, no 2014 predictor")
        h, inf = crosses(possible - y, x, v)
        aligned = sum(i * n for (i, j), n in h.items())
        crossed = sum(j * n for (i, j), n in h.items())
        delta = [aligned - crossed - inf[i] for i in people]
        print(
            "blocks aligned crossed drop-one-delta-min max",
            h.total(),
            aligned,
            crossed,
            min(delta),
            max(delta),
        )


if __name__ == "__main__":
    report(*sys.argv[1:])

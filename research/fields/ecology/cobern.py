"""Aggregate comparisons from PLOS ONE e0157750, table 3."""

import hashlib
import sys
import xml.etree.ElementTree as ET
from itertools import combinations
from pathlib import Path
from statistics import median, variance

DIGEST = "31d6dfa1f25734be7c60c6f3d0b911328c1701653d6681704986ab7103d1a57a"


def read(path):
    data = path.read_bytes()
    if hashlib.sha256(data).hexdigest() != DIGEST:
        raise ValueError("Check XML version")
    table = ET.fromstring(data).findall(".//table-wrap")[2]
    rows = []
    for tr in table.findall(".//tr")[1:]:
        r = [" ".join("".join(c.itertext()).split()) for c in tr]
        assert len(r) == 14
        if r[3]:
            rows.append((r, []))
        else:
            assert not any(r[:10])
        rows[-1][1].append((r[11], round(100000 * float(r[12]))))
    assert len(rows) == 35 and sum(len(s) for _, s in rows) == 68
    out = []
    for r, s in rows:
        if not r[5]:
            continue
        age = r[3]
        adult = (
            age not in {"40–15", "1,5–2"} and int(age.strip(">+").split("–")[0]) >= 20
        )
        early = [v for t, v in s if t in {"16", "26", "36", "46", "71/2 or 81/2"}]
        assert len(early) <= 1
        out.append(
            (
                tuple(round(10 * float(r[k])) for k in (5, 8, 6, 9)),
                adult,
                len(s) > 1,
                early[0] if early else None,
            )
        )
    return out


def describe(pairs):
    a, b, c, d = zip(*pairs, strict=True)
    stats = []
    for x, y in [(a, c), (b, d)]:
        stats.extend([variance(x) / 100, variance(y) / 100, variance(x) / variance(y)])
    deltas = []
    for p, q in combinations(pairs, 2):
        i, j, k, l = [(x - y) ** 2 for x, y in zip(p, q, strict=True)]
        deltas.append((i + j, k + l))
    return (
        stats,
        (sum(x > y for x, y in deltas), sum(x == y for x, y in deltas), len(deltas)),
        [median([p[t] ** 0.5 for p in deltas]) / 10 for t in (0, 1)],
    )


def displays(v):
    return " ".join(f"{z:.3f}" for z in v)


def compare(rows, lower, upper):
    group = [(r[0], lower <= r[3] <= upper) for r in rows if r[1] and r[3] is not None]
    for title, keep in [("both in", 2), ("one in", 1), ("neither in", 0)]:
        distances = []
        for (p, a), (q, b) in combinations(group, 2):
            if a + b == keep:
                i, j, k, l = [(x - y) ** 2 for x, y in zip(p, q, strict=True)]
                distances.append((i + j, k + l))
        print(
            lower,
            upper,
            title,
            len(distances),
            sum(x > y for x, y in distances),
            displays([median([p[t] ** 0.5 for p in distances]) / 10 for t in (0, 1)]),
            *[
                sum(p[t] <= cut**2 for p in distances)
                for cut in (10, 20, 30)
                for t in (0, 1)
            ],
        )


def rank(rows, lower, upper, weight):
    group = [(r[0], lower <= r[3] <= upper) for r in rows if r[1] and r[3] is not None]
    within = []
    mixed = []
    for (p, a), (q, b) in combinations(group, 2):
        i, j, k, l = [(x - y) ** 2 for x, y in zip(p, q, strict=True)]
        if a or b:
            (within if a and b else mixed).append(
                (4 * i + weight * j, 4 * k + weight * l)
            )
    return [
        sum((x[t] > y[t]) + 0.5 * (x[t] == y[t]) for x in mixed for y in within)
        / (len(mixed) * len(within))
        for t in (0, 1)
    ]


def matched(rows, weight):
    def inside(r):
        return 70860 <= r[3] <= 71790

    adults = [r for r in rows if r[1] and r[3] is not None]
    local = [r[0] for r in adults if inside(r)]
    other = [r[0] for r in adults if not inside(r)]

    def score(p, q, t):
        return 4 * (p[t] - q[t]) ** 2 + weight * (p[t + 1] - q[t + 1]) ** 2

    wins = [0, 0]
    n = 0
    for j, p in enumerate(local):
        for k, q in enumerate(local):
            if j == k:
                continue
            for r in other:
                for i, t in enumerate((0, 2)):
                    x, y = score(p, r, t), score(p, q, t)
                    wins[i] += 2 * (x > y) + (x == y)
                n += 1
    return n, wins


def ordering(rows):
    for lower, upper in [(70860, 71790), (70760, 71890)]:
        for weight in (0, 1, 4, 16):
            scores = rank(rows, lower, upper, weight)
            changes = []
            for j, row in enumerate(rows):
                if row[1] and row[3] is not None:
                    early, late = rank(rows[:j] + rows[j + 1 :], lower, upper, weight)
                    changes.append(late - early)
            print(lower, upper, weight, displays([*scores, min(changes), max(changes)]))


def summary(rows):
    print(
        "sample n | C variance dentine bone ratio | N same | joint closer tied pairs | median distances | leave-one ratio ranges C N"
    )
    for title, part in [
        ("all", rows),
        ("adult", [r for r in rows if r[1]]),
        ("single", [r for r in rows if not r[2]]),
        ("multiple", [r for r in rows if r[2]]),
        ("adult single", [r for r in rows if r[1] and not r[2]]),
        ("adult multiple", [r for r in rows if r[1] and r[2]]),
    ]:
        p = [r[0] for r in part]
        stats, counts, dist = describe(p)
        leave = [describe(p[:i] + p[i + 1 :])[0] for i in range(len(p))]
        print(
            title,
            len(p),
            displays(stats),
            *counts,
            displays(dist),
            displays([f(s[k] for s in leave) for k in (2, 5) for f in (min, max)]),
        )
    print(
        "adult first molars | Sr lower upper | carbon margin (tenths) | inside both, dentine only, bone only, neither for Sr inside then outside"
    )
    for lower, upper in [(70860, 71790), (70860, 71670), (70760, 71890)]:
        for margin in [0, 5, 10]:
            counts = [0] * 8
            for (a, _, c, _), adult, _, sr in rows:
                if not adult or sr is None:
                    continue

                def outside(x, margin=margin):
                    return not -188 - margin <= x <= -135 + margin

                counts[
                    4 * (not lower <= sr <= upper) + 2 * outside(a) + outside(c)
                ] += 1
            print(lower, upper, margin, *counts)

    print(
        "adult first molars | Sr lower upper | group pairs closer median distances | counts within 1 2 3 dentine then bone"
    )
    for lower, upper in [(70860, 71790), (70860, 71670), (70760, 71890)]:
        compare(rows, lower, upper)

    print(
        "Sr lower upper N squared weight x4 | rank dentine bone | omit one difference low high"
    )
    ordering(rows)
    print("N squared weight x4 | triples | twice wins dentine bone")
    for weight in (0, 1, 4, 16):
        n, wins = matched(rows, weight)
        print(weight, n, *wins)

    print("first molar adults | sample, in, out, triples, twice wins dentine bone")
    for title, part in [
        ("all", rows),
        ("single", [r for r in rows if not r[2]]),
        ("multiple", [r for r in rows if r[2]]),
    ]:
        group = [70860 <= r[3] <= 71790 for r in part if r[1] and r[3] is not None]
        n, wins = matched(part, 4)
        print(title, sum(group), len(group) - sum(group), n, *wins)


if __name__ == "__main__":
    summary(read(Path(sys.argv[1])))

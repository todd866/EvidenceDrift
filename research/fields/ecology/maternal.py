"""Aggregate checks of mitochondrial label recurrence and dated dietary contrasts."""

import hashlib
import sys
import xml.etree.ElementTree as ET
from collections import Counter
from itertools import combinations
from math import hypot
from pathlib import Path
from statistics import mean
from typing import NamedTuple

import openpyxl


class Record(NamedTuple):
    label: str
    age: int
    err: int
    lo: int
    hi: int
    carbon: int
    nitrogen: int
    depth: float


def load(root):
    for name, key in [
        (
            "main.xml",
            "1cbbe0794107997efd33db616c1eb79aa1cce5a26f9a8e2d129c971d7a074f5f",
        ),
        (
            "book.xlsx",
            "36502c78fbf0968fd7164f7f2b175c2a87503a00ca961b652e0e02ece9c6bd22",
        ),
        (
            "table.jpg",
            "4d9496a10660fe2b125611794fbecc7e58055bf7923d27136590f07095000014",
        ),
    ]:
        if hashlib.sha256((root / name).read_bytes()).hexdigest() != key:
            raise ValueError(f"Check version of {name}")
    main = ET.parse(root / "main.xml")
    assert (
        sum(
            "25 out of 28" in (s := "".join(p.itertext())) and "L0d" in s
            for p in main.findall(".//p")
        )
        == 1
    )
    book = openpyxl.load_workbook(root / "book.xlsx", read_only=True, data_only=True)
    records = [
        r
        for r in book.worksheets[1].values
        if r[0] and r[1] and r[20] and r[0] != "Sample ID"
    ]
    assert len(records) == len({r[0] for r in records}) == 28
    dates = {r[0]: r for r in book.worksheets[2].values if r[0] and r[8]}
    out = []
    for r in records:
        if not r[0].startswith("Matjes River"):
            continue
        d = dates[r[0]]
        assert (d[5] is None) == r[20].strip().startswith("L0d1")
        assert ("**" in r[4]) == (d[5] is None)
        age, err = map(int, d[8].split("±"))
        hi, lo = map(int, d[9].split("-"))
        assert hi > lo
        out.append(
            Record(
                r[20].strip(),
                age,
                err,
                lo,
                hi,
                round(float(d[10]) * 10),
                round(float(d[11]) * 10),
                float(r[17]),
            )
        )
    external = [
        (
            r[20].strip()[:4],
            float(dates[r[0]][10]),
            float(dates[r[0]][11]),
            int(dates[r[0]][8].split("±")[0]),
        )
        for r in records
        if r[0] in dates
        and not r[0].startswith("Matjes River")
        and r[20].startswith("L0d")
    ]
    assert len(external) == 14
    book.close()
    assert len(out) == 8
    return Counter(r[20].strip()[:3] for r in records), out, external


def gaps(p):
    a, b = p
    c = abs(a.carbon - b.carbon)
    n = abs(a.nitrogen - b.nitrogen)
    dt = abs(a.age - b.age)
    return (
        dt,
        max(0, dt - 2 * (a.err + b.err)),
        max(0, a.lo - b.hi, b.lo - a.hi),
        c,
        n,
        hypot(c, n),
        c + n,
        2 * c + n,
        c + 2 * n,
    )


def matchings(rows):
    for p, q in combinations(combinations(rows, 2), 2):
        if not set(p) & set(q):
            yield p, q


def stats(m):
    return [sum(col) for col in zip(*(gaps(p) for p in m), strict=True)]


def partitions(rows):
    # The two size-three clusters are exchangeable.
    for a in combinations(range(8), 3):
        others = sorted(set(range(8)) - set(a))
        for b in combinations(others, 3):
            if a < b:
                c = sorted(set(others) - set(b))
                yield tuple(tuple(rows[i] for i in g) for g in (a, b, c))


def summarize(groups):
    pairs = [p for g in groups for p in combinations(g, 2)]
    cross = [(x, y) for x, y in pairs if (x.age < 4500) != (y.age < 4500)]
    signature = sorted((len(g), sum(x.age < 4500 for x in g)) for g in groups)
    return signature, stats(pairs) + [sum(gaps(p)[j] for p in cross) for j in (3, 4, 5)]


def broad(rows):
    groups = [
        [r for r in rows if r.label.startswith(k)] for k in ("L0d1", "L0d2", "L0d3")
    ]
    assert list(map(len, groups)) == [3, 3, 2]
    sig, obs = summarize(groups)
    print("broad branches | nine sums as above, plus cross-period C N Euclidean")
    print("observed", *(f"{x:.3f}" for x in obs))
    for rule in ("all", "period", "as close", "period and as close"):
        pool = []
        for parts in partitions(rows):
            role, s = summarize(parts)
            if "period" in rule and role != sig:
                continue
            if "as close" in rule and s[0] > obs[0]:
                continue
            pool.append(s)
        print(
            rule,
            len(pool),
            *[sum(x[j] <= v + 1e-8 for x in pool) for j, v in enumerate(obs)],
        )
    print("omit one ranges of unmatched minus matched mean distance in tenths")
    for j in [3, 4, 5]:
        changes = []
        for i in range(len(rows)):
            pairs = list(combinations(rows[:i] + rows[i + 1 :], 2))
            means = [
                mean(
                    gaps((a, b))[j]
                    for a, b in pairs
                    if (a.label[:4] == b.label[:4]) == same
                )
                for same in (False, True)
            ]
            changes.append(means[0] - means[1])
        print(j, f"{min(changes):.3f}", f"{max(changes):.3f}")


def design(rows):
    import numpy as np

    pairs = list(combinations(range(8), 2))
    labels = [r.label[:4] for r in rows]

    def mask(names):
        return [names[i] == names[j] for i, j in pairs]

    indices = [list(x) for x in partitions(list(range(8)))]
    masks = np.array(
        [
            mask([next(k for k, g in enumerate(part) if i in g) for i in range(8)])
            for part in indices
        ]
    )
    observed = np.array(mask(labels))
    ix = np.flatnonzero((masks == observed).all(axis=1)).item()
    fixed = tuple(i for i, v in enumerate(labels) if v == "L0d1")
    subset = np.array([fixed in part for part in indices])
    return np.array(pairs), masks, ix, subset


def sensitivity(rows):
    import numpy as np

    pairs, masks, ix, subset = design(rows)

    def score(data):
        d = data[:, pairs[:, 0]] - data[:, pairs[:, 1]]
        return np.sqrt((d * d).sum(axis=2))

    data = np.array([(r.carbon, r.nitrogen) for r in rows], dtype=float) / 10
    dist = score(data[None])[0]
    batch = np.array([r.label.startswith("L0d1") for r in rows])
    print(
        "common shifts to previously dated rows, tenths C N maximum, grids, first, worst rank, minimum other minus same"
    )
    for x, y in [(3, 5), (6, 10), (10, 10), (20, 20)]:
        shifts = (
            np.array([(a, b) for a in range(-x, x + 1) for b in range(-y, y + 1)]) / 10
        )
        d = score(data + shifts[:, None, :] * batch[None, :, None])
        scores = d @ masks.T
        rank = (scores <= scores[:, ix, None] + 1e-10).sum(axis=1)
        assert np.allclose(scores[:, subset], scores[0, subset])
        gap = (d.sum(axis=1) - 4 * scores[:, ix]) / 21
        print(
            x, y, len(rank), int((rank == 1).sum()), int(rank.max()), f"{gap.min():.3f}"
        )
    print(
        "full, prior dates held, depth cutoffs | retained, same-label pairs, mean matched unmatched, rank with ties, alternatives incl observed"
    )
    for depth, fixed in [
        (0, False),
        (0, True),
        (10, False),
        (20, False),
        (30, False),
        (50, False),
    ]:
        keep = np.array([r.depth >= depth for r in rows])
        valid = keep[pairs].all(axis=1)
        short = masks[:, valid]
        obs = short[ix]
        distinct = np.unique(
            short[subset if fixed else short.sum(axis=1) == obs.sum()], axis=0
        )
        scores = distinct @ dist[valid]
        print(
            depth,
            fixed,
            int(keep.sum()),
            int(obs.sum()),
            *(f"{v:.3f}" for v in [dist[valid][obs].mean(), dist[valid][~obs].mean()]),
            int((scores <= obs @ dist[valid] + 1e-10).sum()),
            len(distinct),
        )
    print("runner-up margin, all and fixed, per mil")
    print(
        *(
            f"{np.sort(a @ dist)[1] - masks[ix] @ dist:.4f}"
            for a in [masks, masks[subset]]
        )
    )
    rng = np.random.default_rng(90731)
    print(
        "jitter x | all and fixed: first, top tenth, median rank | lower within-group mean"
    )
    noise = rng.uniform(-1, 1, (20000, 8, 2)) * [0.3, 0.5]
    for scale in [0.5, 1, 2]:
        d = score(data + scale * noise)
        s = d @ masks.T
        out = []
        for a in (s, s[:, subset]):
            ranks = (a <= s[:, ix, None] + 1e-10).sum(axis=1)
            out.extend(
                [
                    int((ranks == 1).sum()),
                    int((ranks <= a.shape[1] // 10).sum()),
                    float(np.median(ranks)),
                ]
            )
        print(scale, *out, int((4 * s[:, ix] < d.sum(axis=1)).sum()))


def elsewhere(rows):
    import numpy as np

    print(
        "outside Matjes minimum conventional age | n group sizes | same other pairs, means | rank of within sum, placements"
    )
    for low in (0, 500, 1300):
        group = [r for r in rows if r[3] >= low]
        n = len(group)
        points = np.array([[r[1], r[2]] for r in group])
        d = np.linalg.norm(points[:, None, :] - points[None, :, :], axis=2)
        sets = [
            tuple(i for i, r in enumerate(group) if r[0] == k)
            for k in ("L0d1", "L0d2", "L0d3")
        ]
        sizes = list(map(len, sets))

        def score(g, d=d):
            return sum(d[i, j] for i, j in combinations(g, 2))

        within = sum(map(score, sets))
        pairs = sum(k * (k - 1) // 2 for k in sizes)
        other = n * (n - 1) // 2 - pairs
        count = total = 0
        for a in combinations(range(n), sizes[0]):
            left = sorted(set(range(n)) - set(a))
            for c in combinations(left, sizes[2]):
                b = sorted(set(left) - set(c))
                total += 1
                count += int(score(a) + score(b) + score(c) <= within + 1e-8)
        print(
            low,
            n,
            *sizes,
            pairs,
            other,
            f"{within / pairs:.3f}",
            f"{(d.sum() / 2 - within) / other:.3f}",
            count,
            total,
        )


def report(counts, rows, external):
    print("workbook", sorted(counts.items()))
    pair = list(combinations(rows, 2))
    hits = [p for p in pair if p[0].label == p[1].label]
    assert len(hits) == 2 and len(set(sum(hits, ()))) == 4
    print("pairs, matching, calibrated overlaps, matching overlaps")
    print(
        len(pair),
        len(hits),
        sum(gaps(p)[2] == 0 for p in pair),
        sum(gaps(p)[2] == 0 for p in hits),
    )
    print(
        "C14 gap, gap with 2x errors, calibrated interval gap, abs C N differences tenths"
    )
    for p in sorted(hits, key=lambda p: gaps(p)[0]):
        print(*gaps(p)[:5])
    print("matching and other mean gaps")
    for group in (hits, [p for p in pair if p not in hits]):
        print(*(f"{mean(c):.3f}" for c in zip(*map(gaps, group), strict=True)))
    print("threshold, retained, matches")
    for depth in [0, 20, 30, 50, 100]:
        print(
            depth,
            sum(r.depth >= depth for r in rows),
            sum(min(x.depth for x in p) >= depth for p in hits),
        )
    obs = stats(hits)
    print(
        "null, placements | as small or smaller sums: date, with errors, calibrated gap, C, N, Euclidean, absolute, C double, N double"
    )
    for rule in ("all", "period", "as close", "period and as close"):
        pool = []
        for m in matchings(rows):
            if "period" in rule and sorted(sum(x.age < 4500 for x in p) for p in m) != [
                0,
                2,
            ]:
                continue
            if "as close" in rule and stats(m)[0] > obs[0]:
                continue
            pool.append(stats(m))
        print(
            rule,
            len(pool),
            *[sum(x[j] <= v + 1e-8 for x in pool) for j, v in enumerate(obs)],
        )
    print("prefix length, matches, same period, C N tenths mean, calibrated overlaps")
    for k in (3, 4, 5, 6, 7, 8):
        match = [(a, b) for a, b in pair if a.label[:k] == b.label[:k]]
        print(
            k,
            len(match),
            sum((a.age < 4500) == (b.age < 4500) for a, b in match),
            *(f"{mean(gaps(p)[j] for p in match):.3f}" for j in (3, 4)),
            sum(gaps(p)[2] == 0 for p in match),
        )

    broad(rows)
    sensitivity(rows)
    elsewhere(external)


if __name__ == "__main__":
    report(*load(Path(sys.argv[1])))

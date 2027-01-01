"""Aggregate co-inheritance at four published markers. Genotypes stay in memory."""

import hashlib
import re
import sys
from fractions import Fraction
from pathlib import Path
from statistics import correlation, median

import pymupdf

from phasecheck import chromosome, fetch, ld, panels

MARKERS = ["rs3008052", "rs2983527", "rs3008050", "rs3008049"]
BASES = [("C", "T"), ("G", "A"), ("C", "T"), ("A", "G")]


def counts(a, b):
    assert len(a) == len(b)
    return (
        len(a),
        a.count(b"1"),
        b.count(b"1"),
        sum(u == v == 49 for u, v in zip(a, b, strict=True)),
    )


def squared(n, x, y, both):
    assert max(0, x + y - n) <= both <= min(x, y)
    return Fraction((n * both - x * y) ** 2, x * (n - x) * y * (n - y))


def ceiling(n, x, y):
    return max(squared(n, x, y, k) for k in (min(x, y), max(0, x + y - n)))


def dose(a):
    assert len(a) % 2 == 0
    return [x + y - 96 for x, y in zip(a[::2], a[1::2], strict=True)]


def combine(rows):
    return [b"".join(v) for v in zip(*rows, strict=True)]


def cells(rows):
    out = {}
    for lead, *rest in zip(*combine(rows), strict=True):
        key = tuple(rest)
        n, t = out.get(key, (0, 0))
        out[key] = (n + 1, t + int(lead == 49))
    return out


def loss(train, test):
    base = sum(t for n, t in train.values()) / sum(n for n, t in train.values())

    def error(n, t, p):
        return t * (1 - p) ** 2 + (n - t) * p**2

    total = constant = unseen = 0
    for key, (n, t) in test.items():
        p = base
        if key in train:
            size, hits = train[key]
            p = hits / size
        else:
            unseen += n
        total += error(n, t, p)
        constant += error(n, t, base)
    return total, constant, unseen


def joint(rows):
    allcells = cells(rows)
    jointloss, base, _ = loss(allcells, allcells)
    folds = [
        loss(cells(rows[:i] + rows[i + 1 :]), cells([row]))
        for i, row in enumerate(rows)
    ]
    out, ref, unseen = map(sum, zip(*folds, strict=True))
    return 1 - jointloss / base, 1 - out / ref, unseen


def report(rows):
    a, *others = combine(rows)
    print(
        "chromosomes T allFour",
        len(a),
        a.count(b"1"),
        sum(all(x == 49 for x in t) for t in zip(a, *others, strict=True)),
    )
    fit, held, unseen = joint(rows)
    print(
        "joint in-sample, panel-held-out, unseen chromosomes",
        f"{fit:.4f} {held:.4f}",
        unseen,
    )
    for rs, b in zip(MARKERS[1:], others, strict=True):
        n, x, y, k = counts(a, b)
        assert abs(float(squared(n, x, y, k)) - ld(a, b)) < 1e-10
        leave = []
        for i in range(len(rows)):
            sub = combine(rows[:i] + rows[i + 1 :])
            leave.append(ld(sub[0], sub[MARKERS.index(rs)]))
        parts = [counts(row[0], row[MARKERS.index(rs)]) for row in rows]
        cov = sum(h - u * v / m for m, u, v, h in parts)
        vx = sum(u - u * u / m for m, u, v, h in parts)
        vy = sum(v - v * v / m for m, u, v, h in parts)
        print(
            rs,
            y,
            k,
            *(
                f"{z:.4f}"
                for z in (
                    k / x,
                    k / y,
                    ld(a, b),
                    float(ceiling(n, x, y)),
                    correlation(dose(a), dose(b)) ** 2,
                    cov**2 / (vx * vy),
                    min(leave),
                    max(leave),
                )
            ),
        )


def run(pdf):
    assert (
        hashlib.sha256(pdf.read_bytes()).hexdigest()
        == "0f458f3c1cf2cfc5f1d736dc2e11f2a16ca392c1c0959bb8ccf87531820a2164"
    )
    with pymupdf.open(pdf) as doc:
        page = " ".join(doc[7].get_text().split())
        assert (
            "rs2983527, rs3008050, and rs3008049" in page
            and "0.8501, 0.6402, and 0.6140" in page
        )
    table = Path(__file__).with_name("bajau.txt").read_text()
    loci = {
        rs: int(pos)
        for rs, pos in re.findall(r"^(rs\d+) (\d{9}) ", table, re.MULTILINE)
    }
    assert set(loci) == set(MARKERS)
    source = fetch("integrated_call_samples_v3.20130502.ALL.panel")
    entries = [row.split()[:3] for row in source.splitlines()[1:]]
    labels = {k: p.decode() for k, p, _ in entries}
    broad = {p.decode(): g.decode() for _, p, g in entries}
    assert set(labels.values()) == panels and len(entries) == 2504
    alleles = {}
    calls = chromosome("6", [(loci[k], k) for k in MARKERS], labels, alleles)
    assert [alleles[k] for k in MARKERS] == BASES
    data = {p: [calls[k][p] for k in MARKERS] for p in sorted(panels)}
    assert all(0 < a.count(b"1") < len(a) for row in data.values() for a in row)
    digest = hashlib.sha256()
    for p, row in data.items():
        digest.update(p.encode())
        for a in row:
            digest.update(a)
    print("aligned input digest", digest.hexdigest())
    print("all n leadT proxyA both", *counts(*combine(list(data.values()))[:2]))
    print(
        "marker proxyCount both proxyGivenT TgivenProxy r2 ceiling genotypeR2 centeredR2 omitMin omitMax"
    )
    for group in sorted(set(broad.values())):
        names = [p for p in data if broad[p] == group]
        print(group, *names)
        report([data[p] for p in names])
    for j in range(1, 4):
        vals = [ld(row[0], row[j]) for row in data.values()]
        possible = [
            float(ceiling(*counts(row[0], row[j])[:3])) for row in data.values()
        ]
        print(
            MARKERS[j],
            "panel min median max observed>=.8 possible>=.8",
            *(f"{x:.4f}" for x in [min(vals), median(vals), max(vals)]),
            sum(x >= 0.8 for x in vals),
            sum(x >= 0.8 for x in possible),
        )


if __name__ == "__main__":
    run(Path(sys.argv[1]))

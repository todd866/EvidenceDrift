"""Extend the pinned Table S1 extraction in ubrcheck.py."""

from math import log2, fsum, sqrt
from ubrcheck import disc, full, ind, val

common = sorted(disc.keys() & full.keys() & ind.keys() & val.keys())


def dot(a, b):
    return fsum(x * y for x, y in zip(a, b, strict=True))


def compare(group, series):
    a, b = ([log2(d[g][0]) for g in group] for d in (disc, series))
    positive = sum(x * y > 0 for x, y in zip(a, b))
    hit = sum(series[g][1] < 0.05 and x * y > 0 for g, x, y in zip(group, a, b))
    return positive, hit, round(dot(a, b) / sqrt(dot(a, a) * dot(b, b)), 4)


def describe(group):
    print(len(group), *[compare(group, series) for series in (full, ind, val)])


describe(common)
describe([g for g in common if disc[g][1] < 0.05])
describe([g for g in common if disc[g][1] >= 0.05])
describe([g for g in common if disc[g][2] <= 0.1])
for g in sorted(disc):
    if disc[g][2] <= 0.1:
        print(
            g,
            *[
                tuple(round(x, 5) for x in d[g][:2]) if g in d else None
                for d in (disc, full, ind, val)
            ],
        )
print("pairwise")
for d in (full, ind, val):
    keys = sorted(disc.keys() & d.keys())
    print(len(keys), compare(keys, d))

from ubrcheck import book

for tag in ["protein", "RNA", "phospho"]:
    rows = book[f"Assoc_test_FFPE_{tag}"].values
    h = next(rows)
    j = h.index("FDR_sen")
    k = h.index("p.val_sen")
    pairs = sorted((r[k], r[j]) for r in rows if isinstance(r[j], (float, int)))
    n = len(pairs)
    print(
        tag,
        n,
        sum(q <= 0.1 for p, q in pairs),
        sum(round(q, 3) <= 0.1 for p, q in pairs),
    )
    if tag == "protein":
        target = disc["CCDC167"]
        rank = pairs.index(target[1:]) + 1
        print(
            "BH", rank, min(n * p / i for i, (p, q) in enumerate(pairs, 1) if i >= rank)
        )
        print("next", pairs[rank])
        hits = [g for g in common if round(disc[g][2], 3) <= 0.1]
        describe(hits)
        for g in hits:
            print(g, *[d[g] for d in (disc, full, ind, val)])

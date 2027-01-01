"""Preserve all unthresholded marginal ROC curves in the released protein series."""

from elftissue import protein, features, y
from itertools import groupby, product
from collections import Counter
from math import prod

assert len(set(protein.values())) == len(protein) == 135
cells = sorted({features[k][:2] for k in protein})
centres = sorted({b for a, b in cells})
assert cells == list(product(["Metastatic", "Primary"], centres))
runs = []
for label, keys in groupby(sorted(protein, key=protein.get), key=y.get):
    count = Counter(features[k][:2] for k in keys)
    runs.append((label, tuple(count[c] for c in cells)))


def possibilities(r):
    totals = [a + b for a, b in zip(r[:3], r[3:])]
    for a in product(*(range(z + 1) for z in totals)):
        if sum(a) == sum(r[:3]):
            yield a + tuple(z - x for z, x in zip(totals, a))


choices = [list(possibilities(r)) for _, r in runs]
print(len(runs), Counter(map(len, choices)), prod(map(len, choices)))


def sumrows(rows):
    return tuple(map(sum, zip(*rows)))


target = [sumrows([r for z, r in runs if z == label]) for label in (0, 1)]
print(target)


def options(label):
    rr = [c for (z, r), c in zip(runs, choices) if z == label]
    for opt in product(*rr):
        if sumrows(opt) == target[label]:
            yield opt


opts = [list(options(z)) for z in (0, 1)]
print("possible", list(map(len, opts)))
import numpy as np

before = np.cumsum([z == 0 for z, r in runs])
before = before[[i for i, (z, r) in enumerate(runs) if z]]
neg = np.array(opts[0], dtype=np.int32)
cum = np.pad(neg.cumsum(axis=1, dtype=np.int32), ((0, 0), (1, 0), (0, 0)))[:, before, :]


def score(p):
    return np.einsum("ijk,jk->ik", cum, np.array(p, dtype=np.int32))


wins = np.vstack([score(p) for p in opts[1]])
actual = np.zeros(6, dtype=int)
seen = np.zeros(6, dtype=int)
for z, r in runs:
    if z:
        actual += seen * r
    else:
        seen += r
pairs = np.prod(target, axis=0)
print(
    "by cell",
    list(
        zip(
            actual.tolist(),
            wins.min(axis=0).tolist(),
            wins.max(axis=0).tolist(),
            pairs.tolist(),
        )
    ),
)
total = wins.sum(axis=1)
print("total", int(actual.sum()), total.min(), total.max(), pairs.sum())
eq = wins[total == actual.sum()]
print("equal", len(eq), eq.min(axis=0).tolist(), eq.max(axis=0).tolist())
print("below chance possible", ((wins * 2 < pairs).sum(axis=1)).max())
from itertools import combinations

for x in [wins, eq]:
    print(
        "reversals",
        [
            (i, j)
            for i, j in combinations(range(6), 2)
            if (x[:, i] * pairs[j] - x[:, j] * pairs[i]).min()
            < 0
            < (x[:, i] * pairs[j] - x[:, j] * pairs[i]).max()
        ],
    )
    print("weakest", np.unique((x / pairs).argmin(axis=1)).tolist())
    for a, b in zip(range(3), range(3, 6)):
        print(
            "diff",
            a,
            round(min(x[:, a] / pairs[a] - x[:, b] / pairs[b]), 4),
            round(max(x[:, a] / pairs[a] - x[:, b] / pairs[b]), 4),
        )


# Independent direct checks on all reported cell and centre extrema.
def curves(table):
    # Each binary sequence in ascending score order determines the full ROC path.
    return [
        tuple(z for z, r in table for _ in range(sum(r[j] for j in subset)))
        for subset in [range(6), range(3), range(3, 6), [0, 3], [1, 4], [2, 5]]
    ]


def direct(table):
    result = []
    for j in range(6):
        seq = [z for z, r in table for _ in range(r[j])]
        result.append(sum(seq[:i].count(0) for i, v in enumerate(seq) if v))
    return result


reference = curves(runs)
assert direct(runs) == actual.tolist()


def verify(index):
    pi, ni = divmod(int(index), len(opts[0]))
    its = [iter(opts[0][ni]), iter(opts[1][pi])]
    table = [(z, next(its[z])) for z, _ in runs]
    assert curves(table) == reference
    assert [sumrows([r for z, r in table if z == label]) for label in (0, 1)] == target
    assert direct(table) == wins[index].tolist()


for ix in [np.arange(len(total)), np.flatnonzero(total == actual.sum())]:
    verify(ix[total[ix].argmin()])
    verify(ix[total[ix].argmax()])
    for j in range(6):
        verify(ix[wins[ix, j].argmin()])
        verify(ix[wins[ix, j].argmax()])
    for i, j in combinations(range(6), 2):
        diff = wins[ix, i] * pairs[j] - wins[ix, j] * pairs[i]
        verify(ix[diff.argmin()])
        verify(ix[diff.argmax()])
assert int(actual.sum()) == 495 and int(pairs.sum()) == 630
print("order", cells)
print("verified", len(total), len(eq))

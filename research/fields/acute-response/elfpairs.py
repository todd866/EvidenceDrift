"""Counterexamples on real cell counts. No fitted ELF scores."""

from elftissue import by, y, features
from random import Random
from collections import Counter
from math import sqrt
from statistics import mean, stdev
from pathlib import Path

rng = Random(37541199)
folds = [[] for _ in range(5)]
for label in (0, 1):
    people = [k for k in by if y[k] == label]
    rng.shuffle(people)
    for i, k in enumerate(people):
        folds[i % 5].append((label, features[k][:2]))


def layout(fold):
    return [sorted(c for z, c in fold if z == a) for a in (0, 1)]


from ast import literal_eval

# The constructor searched synthetic slots with fixed sums, then used a linear
# assignment to minimise/maximise within-cell concordance for those slots.
# Check the delivered witnesses directly, independently of search heuristics.
source = Path(__file__).with_name("ElfPairs.lean").read_text()
witnesses = [
    literal_eval("(" + line.split("⟨")[1].split("⟩")[0] + ")")
    for line in source.splitlines()
    if line.startswith("def fold")
]
aucs = []
totals = Counter()
for fold, (neg, slots, low, high) in zip(folds, witnesses, strict=True):
    n, p = layout(fold)
    code = {x: i for i, x in enumerate(sorted(set(n + p)))}
    assert sorted(neg) == sorted(code[x] for x in n)
    assert sorted(low) == sorted(high) == sorted(code[x] for x in p)
    assert len(slots) == len(p) and all(0 <= s <= len(n) for s in slots)
    ns = [2 * i + 1 for i in range(len(n))]
    ps = [2 * i for i in slots]
    u = sum(x > z for x in ps for z in ns)
    aucs.append(u / (len(n) * len(p)))
    match = sum(a == b for a in n for b in p)
    totals["matched"] += match
    for tag, cells in [("low", low), ("high", high)]:
        wins = sum(x > z for x, a in zip(ps, cells) for z, b in zip(ns, neg) if a == b)
        totals[tag] += wins
    print(u, len(n) * len(p), match)
avg, se = mean(aucs), stdev(aucs) / sqrt(len(aucs))
assert (round(avg, 3), round(se, 3)) == (0.761, 0.018)
assert totals == {"matched": 147, "low": 38, "high": 145}
print(avg, se, totals)

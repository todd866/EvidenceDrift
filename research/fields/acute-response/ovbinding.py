"""Count possible identity assignments conditional on the clinical-order hypothesis."""

from ovorder import keys, ordered, val
from collections import Counter
from math import factorial, prod


def ranks(x):
    assert len(set(x)) == len(x)
    return [sorted(x).index(a) for a in x]


joint = ranks([s[2] for y, s in ordered])
protein = ranks([val[k][1] for k in keys])
gap = sum((a - b) ** 2 for a, b in zip(joint, protein))
boundary = max(a for a, (y, s) in zip(joint, ordered) if not y)
print("rank cost, cutoff rank (zero based)", gap, boundary)


def count(label):
    js = sorted(a for a, (y, s) in zip(joint, ordered) if y == label)
    ps = sorted(b for b, (y, s) in zip(protein, ordered) if y == label)
    states = Counter({(0, 0, 0): 1})
    for a in js:
        after = Counter()
        for (used, cost, selected), n in states.items():
            for i, b in enumerate(ps):
                bit = 1 << i
                new = cost + (a - b) ** 2
                if not used & bit and new <= gap:
                    after[
                        used | bit, new, selected | bit if a > boundary else selected
                    ] += n
        states = after
    return Counter({(c, m): w for (_, c, m), w in states.items()})


pos, neg = count(True), count(False)
choices = Counter()
for (c, m), w in pos.items():
    if neg[gap - c, 0]:
        choices[m] += w * neg[gap - c, 0]
print(
    "unconstrained",
    prod(factorial(sum(y == a for y, s in ordered)) for a in (True, False)),
)
print("same rank cost, distinct selections", sum(choices.values()), len(choices))
print(
    "always selected, ever selected",
    sum(all(k & (1 << i) for k in choices) for i in range(10)),
    sum(any(k & (1 << i) for k in choices) for i in range(10)),
)
print(
    "maximum changed flags", max((a ^ b).bit_count() for a in choices for b in choices)
)


# Cross-check by enumerating the small-cost bijections, also matching both other correlations.
def doubled_midrank(xs):
    return [2 * sum(z < x for z in xs) + xs.count(x) - 1 for x in xs]


other = [doubled_midrank([s[i] for y, s in ordered]) for i in range(2)]


def enumerate_group(label):
    group = [i for i, (y, s) in enumerate(ordered) if y == label]
    rows = sorted(group, key=lambda i: joint[i])
    target = Counter()

    def walk(k, unused, cost, m, x, z):
        if k == len(rows):
            target[cost, m, x, z] += 1
            return
        r = rows[k]
        for i in unused:
            b = protein[i]
            c = cost + (joint[r] - b) ** 2
            if c <= gap:
                walk(
                    k + 1,
                    unused - {i},
                    c,
                    m | (1 << i) if joint[r] > boundary else m,
                    x + (b - protein[r]) * other[0][r],
                    z + (b - protein[r]) * other[1][r],
                )

    walk(0, set(group), 0, 0, 0, 0)
    return target


left, right = map(enumerate_group, (True, False))
bycost = Counter()
for (c, m, x, z), w in right.items():
    bycost[c] += w
tight = Counter()
total = 0
for (c, m, x, z), w in left.items():
    total += w * bycost[gap - c]
    if right[gap - c, 0, -x, -z]:
        tight[m] += w * right[gap - c, 0, -x, -z]
assert total == sum(choices.values())
print("match all three correlations", sum(tight.values()), len(tight))


# Independent recount using all row-to-person links within the cost budget.
# Only the final matched count and aggregate selection differences are printed.
def verify():
    from scipy.stats import rankdata
    import numpy as np

    profiles = np.array([s for _, s in ordered])
    twice = np.rint(2 * rankdata(profiles, axis=0)).astype(int)
    p = rankdata([val[k][1] for k in keys]).astype(int)
    target = p @ twice
    outcome = [y for y, s in ordered]
    n = len(keys)
    # Visit expensive-to-match extremes first. Bound remaining cost using
    # the minimal sorted pairing for each response class.
    todo = sorted(range(n), key=lambda i: -abs(int(twice[i, 2]) - 20))
    assignment = [-1] * n
    masks = Counter()

    def visit(k, unused, cost):
        if k == n:
            if np.array_equal(p[assignment] @ twice, target):
                masks[
                    sum(
                        1 << assignment[i]
                        for i in range(n)
                        if int(twice[i, 2]) > 2 * (boundary + 1)
                    )
                ] += 1
            return
        for y in (True, False):
            a = sorted(joint[i] for i in todo[k:] if outcome[i] == y)
            b = sorted(protein[i] for i in unused if outcome[i] == y)
            cost_bound = sum((x - z) ** 2 for x, z in zip(a, b, strict=True))
            if cost + cost_bound > gap:
                return
        i = todo[k]
        for j in unused:
            if outcome[i] != outcome[j]:
                continue
            c = cost + (joint[i] - protein[j]) ** 2
            if c <= gap:
                assignment[i] = j
                visit(k + 1, unused - {j}, c)

    visit(0, set(range(n)), 0)
    assert masks == tight
    print(
        "recount, always selected, ever selected, maximum different flags",
        sum(masks.values()),
        sum(all(m & (1 << i) for m in masks) for i in range(n)),
        sum(any(m & (1 << i) for m in masks) for i in range(n)),
        max((a ^ b).bit_count() for a in masks for b in masks),
    )


if __name__ == "__main__":
    verify()

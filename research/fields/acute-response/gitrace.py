"""Requires girows.py alongside this file. Intervals read from Fig 5a, top to bottom."""

import io, contextlib

with contextlib.redirect_stdout(io.StringIO()):
    from girows import appendix, t, ids, se, sp, a4, observed, pool, read, txt
import numpy as np
from scipy.stats import beta
from itertools import product

sensCI = [
    (61, 79),
    (71, 91),
    (26, 44),
    (50, 68),
    (68, 87),
    (55, 69),
    (45, 79),
    (28, 77),
    (29, 59),
    (68, 93),
    (72, 87),
    (84, 96),
    (46, 88),
    (57, 81),
    (67, 82),
    (85, 96),
    (27, 79),
    (34, 64),
    (59, 74),
    (36, 51),
    (26, 58),
    (66, 81),
    (83, 99),
    (61, 75),
    (87, 97),
    (35, 60),
    (52, 62),
    (49, 83),
    (26, 48),
    (75, 90),
]
specCI = [
    (37, 71),
    (66, 87),
    (15, 46),
    (24, 46),
    (4, 28),
    (6, 18),
    (57, 88),
    (10, 82),
    (74, 95),
    (65, 91),
    (56, 85),
    (48, 68),
    (56, 94),
    (49, 79),
    (58, 88),
    (37, 67),
    (5, 85),
    (23, 83),
    (62, 76),
    (65, 90),
    (3, 12),
    (75, 95),
    (40, 97),
    (45, 61),
    (62, 83),
    (35, 61),
    (14, 32),
    (55, 88),
    (39, 78),
    (67, 84),
]


def interval(k, n):
    return tuple(
        int(x * 100 + 0.5)
        for x in (k / n, beta.ppf(0.025, k, n - k + 1), beta.ppf(0.975, k + 1, n - k))
    )


def audit():
    for j, i in enumerate(ids):
        if not i:
            continue
        a, b, u, v = observed(i)
        pair = interval(a, a + v), interval(u, u + b)
        expect = (se[j], *sensCI[j]), (sp[j], *specCI[j])
        assert pair == expect, (j + 1, pair, expect)


audit()


def invert(p, lo, hi):
    x, n = np.triu_indices(1001, 1)
    mask = (x > 0) & (abs(100 * x / n - p) <= 0.5)
    x, n = x[mask], n[mask]
    keep = (abs(100 * beta.ppf(0.025, x, n - x + 1) - lo) <= 0.5) & (
        abs(100 * beta.ppf(0.975, x + 1, n - x) - hi) <= 0.5
    )
    return [(int(k), int(m - k)) for k, m in zip(x[keep], n[keep])]


extra = []
for j, i in enumerate(ids):
    if i:
        continue
    variants = [
        (a, b, u, v)
        for (a, v), (u, b) in product(
            invert(se[j], *sensCI[j]), invert(sp[j], *specCI[j])
        )
    ]
    print("forest position, candidate TP, FP, TN, FN", j + 1, variants)
    extra.append(variants)
assert list(map(len, extra)) == [3, 2]
rows = [r for k in range(1, 6) for r in appendix(k)]
for options in extra:
    for candidate in options:
        assert not any(sorted(map(int, r[6:10])) == sorted(candidate) for r in rows)
print(
    "appendix rows, sample totals, case+control totals, diagnostic cell totals",
    len(rows),
    *[
        sum(sum(map(int, r[start:end])) for r in rows)
        for start, end in [(12, 13), (10, 12), (6, 10)]
    ]
)
assert "25,847" in txt(t)
ye = read(6829842, "a43e42364c0d04a5b4f10388d0af64c52bd0c26a59c9d27526517109edc2ad98")
tian = read(6573007, "b2bd2cb9b80de1f04cf4128d1b921aec874b939c3abb65f1108654e7c3bb5e49")
assert all(
    term in txt(ye)
    for term in [
        "156 patients with CRC",
        "66 healthy controls",
        "0.7371",
        "0.8152",
        "0.7028",
        "0.8347",
    ]
)
assert all(term in txt(tian) for term in ["0.731", "0.707", "0.908", "0.408"])
assert all(r[5].replace("/", ".") == "0.8346" for r in a4[23:26])
for scenario, correct in [("as plotted", False), ("ten reoriented", True)]:
    base = [observed(i, correct) for i in ids if i]
    estimates = np.array([pool(base + list(pair), 48) for pair in product(*extra)])
    print(scenario, "min, max", estimates.min(axis=0), estimates.max(axis=0))
    print("drop Ye", pool([observed(i, correct) for i in ids if i and i != 24], 48))
    print(
        "appendix-only, hypothetical repeat",
        pool(base + [observed(24, correct)] * 2, 48),
    )

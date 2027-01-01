"""Paired DeLong reconstruction from published joint scores. Requires openpyxl and SciPy."""

from ovscores import book, d, v, dl, vl, dis, val
from math import erfc, sqrt
from statistics import mean, variance
from itertools import combinations


def read(tag, people, labels):
    rows = book[tag].values
    assert next(rows) == (
        "Samples",
        "Pred.scores.brca",
        "Pred.scores.brca.loh",
        "Pred.scores.brca.loh.prot",
    )
    out = {}
    for sample, *scores in rows:
        pid = labels[sample]
        assert pid not in out and all(0 <= s <= 1 for s in scores)
        out[pid] = (people[pid][2] == "refractory", scores)
    return out


def test(rows, i, j):
    pos = [s for y, s in rows if y]
    neg = [s for y, s in rows if not y]

    def mat(k):
        return [[(x[k] > y[k]) + 0.5 * (x[k] == y[k]) for y in neg] for x in pos]

    a, b = mat(i), mat(j)
    delta = [[v - u for u, v in zip(r, s)] for r, s in zip(a, b)]

    def part(m):
        return variance([mean(r) for r in m]) / len(m)

    se = sqrt(part(delta) + part(list(zip(*delta))))
    diff = mean(map(mean, delta))
    return mean(map(mean, a)), mean(map(mean, b)), erfc(abs(diff) / (sqrt(2) * se))


from scipy.stats import spearmanr, mannwhitneyu
from math import isclose


def audit(rows, protein, keys):
    for j in range(3):
        a = [s[j] for y, s in rows if y]
        b = [s[j] for y, s in rows if not y]
        u = mannwhitneyu(a, b, method="asymptotic").statistic
        auc = u / (len(a) * len(b))
        assert isclose(auc, test(rows, j, (j + 1) % 3)[0])
        rho = spearmanr(
            [protein[k][1] for k in keys], [s[j] for y, s in rows]
        ).statistic
        print(
            j,
            "U, pairs, AUC, rho, TP before first FP",
            u,
            len(a) * len(b),
            round(auc, 6),
            round(float(rho), 6),
            sum(x > max(b) for x in a),
        )
    print(
        "DeLong two-sided",
        [round(test(rows, i, j)[2], 8) for i, j in combinations(range(3), 2)],
    )


for tag, people, labels, protein in [
    ("FFPE_genomic_protein", d, dl, dis),
    ("FFPE_valid_genomic_protein", v, vl, val),
]:
    data = read(tag, people, labels)
    assert data.keys() <= protein.keys()
    print(tag, "matched by label")
    rows = list(data.values())
    audit(rows, protein, list(data))
keys = [k for k in v if k in data]
assert keys == [k for k in val if k in data] and len(keys) == 19
assert list(data) == sorted(
    data, key=lambda k: next(l for l, a in vl.items() if a == k)
)
ordered = [(val[k][0], s) for k, (_, s) in zip(keys, rows, strict=True)]
print(
    "positionally matched validation, identities retained, labels changed",
    sum(a == b for a, b in zip(keys, data)),
    sum(y != z for (y, _), (z, _) in zip(ordered, rows)),
)
audit(ordered, val, keys)
assert len({s[2] for y, s in rows}) == 19 and sum(y for y, s in rows) == 10
# Enumerate all outcome assignments with the observed counts and AUC rounding to .98.
rank = sorted(range(19), key=lambda i: rows[i][1][2])
for idx in combinations(range(19), 10):
    if sum(idx) - 45 != 88:
        continue
    pos = {rank[j] for j in idx}
    alt = [(i in pos, s) for i, (_, s) in enumerate(rows)]
    print(
        "AUC 88/90, clinical order?",
        alt == ordered,
        "half two-sided p values",
        [round(test(alt, i, j)[2] / 2, 7) for i, j in combinations(range(3), 2)],
    )

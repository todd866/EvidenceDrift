"""Aggregate audit of the ovarian pathology benchmark. No slide images needed."""

from ovscores import dis, d
from hashlib import sha256
from pathlib import Path
from urllib.request import urlopen
from io import BytesIO
from collections import Counter, defaultdict
from random import Random
from statistics import mean
from openpyxl import load_workbook

url = "https://www.cancerimagingarchive.net/wp-content/uploads/PTRC-HGSOC_List_clincal_data.xlsx"
cache = Path("tcia.xlsx")
data = cache.read_bytes() if cache.exists() else urlopen(url, timeout=90).read()
if (
    sha256(data).hexdigest()
    != "a61453ed2174cfbbe8a63be47387f6f05dc58c12eb8b809464d7947ae8ec6fc3"
):
    raise ValueError("Archive changed")
rows = load_workbook(BytesIO(data), read_only=True).active.values
h = next(rows)
assert [h[i] for i in (1, 2, 3, 5, 9, 11, 12)] == [
    "Patient ID",
    "Sample Source",
    "Sample ID",
    "Image ID",
    "Neo-adjuvant",
    "Tumor response",
    "Tumor type",
]
by = defaultdict(list)
for row in rows:
    by[row[1]].append(row)
assert by.keys() == d.keys()
print(
    "images, samples, people",
    *[len({r[i] for rows in by.values() for r in rows}) for i in [5, 3, 1]]
)
features = {}
for k, rows in by.items():
    assert {r[11].lower() for r in rows} == {d[k][2]}
    assert {r[2] for r in rows} == {d[k][1]}
    tissue = {r[12] for r in rows}
    assert tissue <= {"Primary", "Metastatic"}
    code = "Mix" if len(tissue) > 1 else next(iter(tissue))
    assert code == d[k][4]
    neo = tuple(sorted({r[9] for r in rows}))
    features[k] = (code, d[k][1], neo)
print("prior treatment flags", Counter(x[2] for x in features.values()))
y = {k: int(d[k][2] == "refractory") for k in d}
print(Counter((x[0], y[k]) for k, x in features.items()))


def auc(keys, s, group=lambda k: 0):
    u = n = 0
    for i in keys:
        if not y[i]:
            continue
        for j in keys:
            if y[j] or group(i) != group(j):
                continue
            u += (s[i] > s[j]) + 0.5 * (s[i] == s[j])
            n += 1
    return u, n, u / n


t = {k: {"Primary": 0, "Mix": 1, "Metastatic": 2}[x[0]] for k, x in features.items()}
print("tissue only", auc(d, t))
for site in sorted({x[1] for x in features.values()}):
    print(site, auc([k for k in d if features[k][1] == site], t))
protein = {k: s for k, (a, s) in dis.items()}
for f in (lambda k: 0, lambda k: t[k], lambda k: features[k][:2]):
    print("protein", auc(dis, protein, f))


def estimate(train, test, order):
    counts = Counter(features[k][:order] for k in train)
    cases = Counter(features[k][:order] for k in train if y[k])
    return {
        k: (cases[features[k][:order]] + 1) / (counts[features[k][:order]] + 2)
        for k in test
    }


rng = Random(37541199)
results = {j: [] for j in range(1, 4)}
for rep in range(500):
    folds = [[] for _ in range(5)]
    for label in (0, 1):
        group = [k for k in by if y[k] == label]
        rng.shuffle(group)
        for i, k in enumerate(group):
            folds[i % 5].append(k)
    for order in results:
        results[order].append(
            mean(auc(g, estimate(by.keys() - set(g), g, order))[2] for g in folds)
        )
for order, values in results.items():
    print(order, mean(values), sorted(values)[12], sorted(values)[487])
for site in sorted({x[1] for x in features.values()}):

    held = [k for k in by if features[k][1] == site]
    print(
        "unseen centre, tissue only",
        site,
        auc(held, estimate(by.keys() - set(held), held, 1)),
    )
print("matched on all three", auc(dis, protein, lambda k: features[k]))
from fractions import Fraction

for order in (1, 2, 3):
    cell = Counter(x[:order] for x in features.values())
    cases = Counter(x[:order] for k, x in features.items() if y[k])
    best = {k: Fraction(cases[x[:order]], cell[x[:order]]) for k, x in features.items()}
    print("pooled oracle", order, len(cell), auc(by, best))

"""Audit Table S1 patient overlap locally. Only aggregate counts leave the script."""

from hashlib import sha256
from pathlib import Path
from urllib.request import urlopen
from io import BytesIO
import openpyxl

url = "https://pmc-oa-opendata.s3.amazonaws.com/PMC10414761.1/NIHMS1918576-supplement-MMC1.xlsx"
cache = Path("mm1.xlsx")
data = cache.read_bytes() if cache.exists() else urlopen(url, timeout=120).read()
if (
    sha256(data).hexdigest()
    != "6e46fa0cb3023173a3643e95ce0360c44cfabb0ed737e9a05f70473dad552340"
):
    raise ValueError("Table S1 changed")
book = openpyxl.load_workbook(BytesIO(data), read_only=True, data_only=True)


from collections import Counter
from fractions import Fraction


def cohort(sheet):
    rows = book[sheet].values
    h = next(rows)
    assert [h[i] for i in (1, 5, 8, 10, 11, 17, 19)] == [
        "Patient ID",
        "Patient Age",
        "Neo-adjuvant",
        "Tumor response",
        "Tumor type",
        "Sample ID",
        "Sample Source",
    ]
    labels, people = {}, {}
    for r in rows:
        if r[10] not in ("sensitive", "refractory"):
            continue
        pid = r[1]
        entry = (r[5], r[19], r[10], r[8], r[11])
        assert pid not in people or people[pid] == entry
        assert r[0] not in labels or labels[r[0]] == pid
        people[pid] = entry
        labels[r[0]] = pid
    print(sheet, len(labels), len(people))
    return people, labels


d, dl = cohort("FFPE_Discovery_clinical")
f, fl = cohort("Frozen_clinical")
shared = d.keys() & f.keys()
assert len(shared) == 43 and all(d[k][:3] == f[k][:3] for k in shared)
assert {x[7:12] for x in dl} & {x[7:12] for x in fl} == {
    x[7:12] for x in fl if fl[x] in shared
}
pairs = list(book["FFPEFrozen_overlap_corr_protein"].values)[1:]
paired = {dl[a] for a, b, c in pairs}
assert all(dl[a] == fl[b] for a, b, c in pairs)
assert paired == {k for k in shared if d[k][4] == f[k][4]}
assert len(paired) == len(pairs) == 29
print("shared, paired", len(shared), len(paired))
print(
    "additional by specimen type", Counter((d[k][4], f[k][4]) for k in shared - paired)
)
train = {k for k in d if d[k][3] == "no" and d[k][4] in ("Primary", "Metastatic")}
eligible = {k for k in f if f[k][3] == "no"}
test = eligible - paired


def counts(data, keys):
    return tuple(
        sum(data[k][2] == label for k in keys) for label in ("sensitive", "refractory")
    )


print("discovery S,R", counts(d, train))
for key, group in [
    ("paired", eligible & paired),
    ("remaining", test),
    ("shared with training", test & train),
    ("disjoint from training", test - train),
    ("absent from discovery", test - d.keys()),
]:
    print(key, counts(f, group))
s, r = counts(f, test)
a, b = counts(f, test - train)
assert (s, r, a, b) == (22, 12, 17, 11)
print("one FP specificity", 1 - 1 / s)
print(
    "minimum negatives with zero FP for one-sided 95% lower bound >= .98",
    next(n for n in range(1, 1000) if 0.05 ** (1 / n) >= 0.98),
)
# Ordinary unweighted ROC AUC, ties count half, rounded to nearest .01.
scores = [
    Fraction(i, 2) for i in range(2 * s * r + 1) if 157 * s * r <= 100 * i < 159 * s * r
]
print("possible concordant equivalents", scores)
print(
    "outer bounds",
    max(0, min(scores) - (s * r - a * b)) / (a * b),
    min(1, max(scores) / (a * b)),
)

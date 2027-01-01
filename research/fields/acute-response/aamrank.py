"""Check the deposited 98 model summaries. Standard library only."""

from collections import Counter
from fractions import Fraction as Q
import hashlib, io, urllib.request, zipfile, xml.etree.ElementTree as E

urls = [
    "https://journals.plos.org/plosone/article/file?type=supplementary&id=10.1371/journal.pone.0340586.s010",
    "https://pmc-oa-opendata.s3.amazonaws.com/PMC12788691.1/pone.0340586.s010.xlsx",
]


def fetch(url):
    with urllib.request.urlopen(url, timeout=45) as f:
        raw = f.read()
    if (
        hashlib.sha256(raw).hexdigest()
        != "98dd52b1244fb65cba2c2b31b2f837f74ee420bc0bffb0b157a4ddb1016b3965"
    ):
        raise ValueError("Source changed. Recheck the workbook.")
    return raw


a, b = map(fetch, urls)
assert a == b
with zipfile.ZipFile(io.BytesIO(a)) as book:
    strings = [
        "".join(el.itertext()) for el in E.fromstring(book.read("xl/sharedStrings.xml"))
    ]
    cells = {}
    for cell in E.fromstring(book.read("xl/worksheets/sheet1.xml")).iterfind(".//{*}c"):
        v = cell.findtext("{*}v")
        if v is not None:
            cells[cell.get("r")] = strings[int(v)] if cell.get("t") == "s" else Q(v)
assert [cells[k + "2"] for k in "BCDEFG"] == [
    "TCGA",
    "METABIRC",
    "GSE96058",
    "VAR",
    "MEAN",
    "Features",
]


def stats(x):
    mean = sum(x) / len(x)
    return mean, sum((v - mean) ** 2 for v in x) / (len(x) - 1)


rows = {}
for i in range(3, 101):
    name, x, y, z, var, mean, n = [cells[k + str(i)] for k in "ABCDEFG"]
    assert 0 <= min(x, y, z) <= max(x, y, z) <= 1
    m, v = stats([x, y, z])
    assert max(abs(v - var), abs(m - mean)) < Q(1, 10**12)
    if 5 <= n <= 15:
        rows[i] = (x, y, z)
        print(i, name, int(n), *[round(float(q), 7) for q in (m, v, *stats([y, z]))])
assert set(rows) == {3, 55, 56, 76, 96}
assert cells["A3"] == "Lasso+StepCox[both]"
assert rows[3] == rows[76] and rows[55] == rows[56]
for start in [0, 1]:
    scores = {i: stats(v[start:]) for i, v in rows.items()}
    for k, op in enumerate([max, min]):
        best = op(x[k] for x in scores.values())
        print(
            "skip, metric, best rows",
            start,
            k,
            [i for i, x in scores.items() if x[k] == best],
        )


def weighted(i, w):
    x, y, z = rows[i]
    return w * x + (1 - w) * (y + z) / 2


diffs = [weighted(3, w) - weighted(96, w) for w in [0, 1]]
cross = diffs[0] / (diffs[0] - diffs[1])
assert weighted(3, cross) == weighted(96, cross)
print("TCGA weight at tie with row 96", float(cross))
for i in [96, 55]:
    m, v = stats(rows[3])
    u, t = stats(rows[i])
    print(
        "mean minus lambda times sample variance, tie with", i, float((m - u) / (v - t))
    )

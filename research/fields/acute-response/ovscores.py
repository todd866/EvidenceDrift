"""Join two public supplements locally. Output aggregate results only."""

from ovsplit import d, dl, f, fl, train, test, eligible, paired, cohort
from hashlib import sha256
from pathlib import Path
from urllib.request import urlopen
from io import BytesIO
import openpyxl

url = "https://pmc-oa-opendata.s3.amazonaws.com/PMC10414761.1/NIHMS1918576-supplement-MMC4.xlsx"
cache = Path("mm4.xlsx")
data = cache.read_bytes() if cache.exists() else urlopen(url, timeout=120).read()
if (
    sha256(data).hexdigest()
    != "f318ed9d2fac341097a8b1be3e034753f6d427bdeeb0cd2b92eb715cadadb6ab"
):
    raise ValueError("Prediction supplement changed")
book = openpyxl.load_workbook(BytesIO(data), read_only=True, data_only=True)
v, vl = cohort("FFPE_Pilot_clinical")


def read(tag, labels, people):
    rows = book[tag + "_pred_scores"].values
    assert next(rows) == ("Samples", "Pred.scores")
    out = {}
    for label, score in rows:
        assert label in labels
        k = labels[label]
        assert k not in out and 0 <= score <= 1
        out[k] = (people[k][2] == "refractory", score)
    return out


dis = read("FFPE", dl, d)
nov = read("Frozen_nonoverlap", fl, f)
ov = read("Frozen_overlap", fl, f)
val = read("FFPE_valid", vl, v)
print(
    "set differences",
    len(dis.keys() ^ train),
    len(nov.keys() ^ test),
    len(ov.keys() ^ (eligible & paired)),
)
print("shared", len(nov.keys() & dis.keys()), len(nov.keys() & d.keys()))
clean = {k: w for k, w in nov.items() if k not in dis}
new = {k: w for k, w in nov.items() if k not in d}


def partition(group):
    return [
        sorted([s for y, s in group.values() if y == a], reverse=True)
        for a in (False, True)
    ]


def evaluate(name, group, threshold):
    neg, pos = partition(group)
    u = sum((x > y) + 0.5 * (x == y) for x in pos for y in neg)
    n = len(neg) * len(pos)
    print(
        name,
        len(neg),
        len(pos),
        u,
        n,
        round(u / n, 5),
        "TP before first FP",
        sum(x > neg[0] for x in pos),
        "TP FP at discovery cutoff",
        sum(x > threshold for x in pos),
        sum(x > threshold for x in neg),
    )


cut = partition(dis)[0][1]
for name, group in [
    ("disc", dis),
    ("nov", nov),
    ("clean", clean),
    ("new", new),
    ("ov", ov),
    ("val", val),
]:
    evaluate(name, group, cut)

from collections import Counter
from math import comb

assert dis.keys() == train and nov.keys() == test and ov.keys() == eligible & paired
assert not val.keys() & dis.keys()
assert max(s for g in (nov, ov, val) for y, s in g.values()) < cut


def exact(group, subset):
    """Count retained subsets by class counts and concordant pairs, in ascending score order."""
    n, p = map(len, partition(group))
    neg, pos = partition(subset)
    a, b = len(neg), len(pos)
    assert len({s for y, s in group.values()}) == n + p
    u = sum(x > y for x in pos for y in neg)
    count = Counter({(0, 0, 0): 1})
    for positive, score in sorted(group.values(), key=lambda row: row[1]):
        added = Counter()
        for (i, j, w), mult in count.items():
            if positive and j < b:
                added[i, j + 1, w + i] += mult
            if not positive and i < a:
                added[i + 1, j, w] += mult
        count.update(added)
    hist = {w: v for (i, j, w), v in count.items() if i == a and j == b}
    total = sum(hist.values())
    assert total == comb(n, a) * comb(p, b)
    assert sum(w * v for w, v in hist.items()) * n * p == total * a * b * sum(
        x > y for x in partition(group)[1] for y in partition(group)[0]
    )
    tail = sum(v for w, v in hist.items() if w <= u)
    print("retained S,R, at or below, total, fraction", a, b, tail, total, tail / total)


exact(nov, clean)
exact(nov, new)
exact(clean, new)

from itertools import combinations, product


def by_type(group, subset):
    """Condition on both outcome and primary/metastatic counts."""
    types = ["Primary", "Metastatic"]

    def cells(g, y, t):
        return [s for k, (a, s) in g.items() if a == y and f[k][4] == t]

    neg, pos = partition(subset)
    u = sum(x > y for x in pos for y in neg)
    choices = [
        list(combinations(cells(group, True, t), len(cells(subset, True, t))))
        for t in types
    ]
    total = tail = 0
    for left, right in product(*choices):
        hist = Counter({0: 1})
        for t in types:
            target = len(cells(subset, False, t))
            values = [sum(x > y for x in left + right) for y in cells(group, False, t)]
            counts = Counter(map(sum, combinations(values, target)))
            merged = Counter()
            for i, wi in hist.items():
                for j, wj in counts.items():
                    merged[i + j] += wi * wj
            hist = merged
        total += sum(hist.values())
        tail += sum(v for w, v in hist.items() if w <= u)
    print("matched on type and response", tail, total, tail / total)


by_type(nov, clean)
by_type(nov, new)
by_type(clean, new)
print(
    "minimum discovery FP for one frozen NOV detection",
    sum(x >= max(partition(nov)[1]) for x in partition(dis)[0]),
)

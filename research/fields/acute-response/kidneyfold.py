"""Audit aggregate scores in PLOS ONE S5. Python 3 + openpyxl. No patient rows."""

from hashlib import sha256
from io import BytesIO
from itertools import product
from statistics import mean, stdev
from urllib.request import urlopen
from openpyxl import load_workbook

url = "https://journals.plos.org/plosone/article/file?type=supplementary&id=10.1371/journal.pone.0351905.s006"
data = urlopen(url, timeout=60).read()
if (
    sha256(data).hexdigest()
    != "f3a4a8be1baecd84bc4e6f48bb1468abdcd1398837e29ff8f7dcf2fa6557b7bd"
):
    raise ValueError("S5 changed")
w = load_workbook(BytesIO(data), read_only=True, data_only=True)
rows = list(w["Model selection"].values)[1:]
assert len(rows) == len({r[1] for r in rows}) == 117
scores = {}
failed = []
eps = 1e-12
for r in rows:
    v = tuple(x for x in r[2:7] if x is not None)
    assert len(v) == r[9] and abs(mean(v) - r[7]) < eps and abs(stdev(v) - r[8]) < eps
    if len(v) == 5:
        scores[r[1]] = v
    else:
        assert len(v) == 4 and r[6] is None and r[1].startswith("RSF +")
        failed.append(v)
assert len(scores) == 98
order = sorted(scores, key=lambda k: -mean(scores[k]))
assert all(
    r[0] == i and abs(r[7] - mean(scores[k])) < eps
    for i, (r, k) in enumerate(zip(rows, order), 1)
)
best = order[0]
print(
    "complete, unique profiles, incomplete",
    len(order),
    len(set(scores.values())),
    len(failed),
)
for k in [best, order[1], "CoxBoost + GBM"]:
    print(k, order.index(k) + 1, mean(scores[k]))


def winners(indices):
    totals = {k: sum(v[i] for i in indices) for k, v in scores.items()}
    high = max(totals.values())
    return [k for k, t in totals.items() if high - t < eps]


for j in range(5):
    print(
        "omit",
        j + 1,
        winners([i for i in range(5) if i != j]),
        "rank on omitted fold alone",
        1 + sum(v[j] > scores[best][j] + eps for v in scores.values()),
    )
sole = tied = 0
ever = set()
for indices in product(range(5), repeat=5):
    top = winners(indices)
    ever.update(top)
    if best in top:
        if len(top) == 1:
            sole += 1
        else:
            tied += 1
print(
    "sole, tied, displaced, ever top incl ties",
    sole,
    tied,
    3125 - sole - tied,
    len(ever),
)
required = [sum(scores[best]) - sum(v) for v in failed]
print(
    "minimum missing score to tie, observed max fold 5, could beat at 1",
    min(required),
    max(v[4] for v in scores.values()),
    sum(x < 1 - eps for x in required),
)
locked = {
    r[2]: r[4]
    for r in w["Locked performance"].values
    if r[0] == best and r[1] == "Harrell C-index"
}
avg = mean([locked["TCGA_validation"], locked["E-MTAB-1980"]])
print(locked, avg, "difference from rounded Fig 6B winner", 0.735 - avg)


# Minimum total variation from equal fold weights to a tie.
# For each competitor, move mass to the smallest gap from the largest
# gaps first. Each source has at most 1/5 to give.
def radius(k):
    gaps = [a - b for a, b in zip(scores[best], scores[k])]
    dest = gaps.index(min(gaps))
    if min(gaps) > eps:
        return (float("inf"), k, [])
    margin = mean(gaps)
    weights = [0.2] * 5
    for j in sorted(range(5), key=lambda i: -gaps[i]):
        gain = gaps[j] - gaps[dest]
        if gain <= eps:
            break
        move = min(0.2, margin / gain)
        weights[j] -= move
        weights[dest] += move
        margin -= move * gain
        if margin < eps:
            break
    assert abs(sum(a * b for a, b in zip(weights, gaps))) < eps
    return (sum(abs(x - 0.2) for x in weights) / 2, k, weights)


print("nearest tie", min(radius(k) for k in order[1:]))

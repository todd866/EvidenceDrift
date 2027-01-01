import csv
from hashlib import sha256
from urllib.request import urlopen
from collections import Counter
from math import comb
from itertools import combinations
from statistics import mean

sources = {
    "QIDS": ("5f9b7", "983b08495abf46262672256e758d775451e69a7ebc086b54784149b0b03c060a"),
    "HAMD": ("exgdr", "4c2883f264d8fea5abf36d4697708724e53f0b907dd6a1413653c66b8ef1552f"),
    "MADRS": ("6nb7p", "e6393f84ee31f4dd779870f0cd8f360ebb804a0e991fb54c7dca36149b0ecb0c"),
    "BDI": ("vqrpg", "f17f154700d1c6b0682311ee43ee04f50255b6b1665fdc7fd63b1da8322f751b"),
}
data = {}
arm = {}
for scale, (key, digest) in sources.items():
    raw = urlopen(f"https://osf.io/download/{key}/", timeout=40).read()
    if sha256(raw).hexdigest() != digest:
        raise ValueError("source changed")
    scores = data[scale] = {}
    for r in csv.DictReader(raw.decode().splitlines()):
        i = r["ID"]
        if not i or i in scores or arm.setdefault(i, r["Condition"]) != r["Condition"]:
            raise ValueError("invalid participant linkage")
        scores[i] = int(r[scale+"_BL"]), int(r[scale+"_FU"])

common = set.intersection(*(set(x) for x in data.values()))


def permutation(u, v):
    # Exact two-sided permutation tail for a difference of mean paired gaps.
    counts = Counter(u+v)
    n, m = len(u), len(v)
    observed = abs(sum(u)*m - sum(v)*n)
    tail = 0
    for pos in range(counts[1]+1):
        for neg in range(counts[-1]+1):
            zero = n-pos-neg
            if not 0 <= zero <= counts[0]:
                continue
            if abs((pos-neg)*(m+n)-n*sum(u+v)) >= observed:
                tail += comb(counts[1], pos)*comb(counts[-1], neg)*comb(counts[0], zero)
    return tail/comb(n+m, n)


def report(ids, strict=False):
    print("strict threshold", strict)
    groups = [[i for i in ids if arm[i] == c] for c in ("P", "E")]
    flags = {i: {s: int(2*v[i][1] < v[i][0] if strict else 2*v[i][1] <= v[i][0])
                 for s, v in data.items()} for i in ids}
    for g in groups:
        print(arm[g[0]], len(g), "counts", [sum(flags[i][s] for i in g) for s in data],
              "number positive 0 to 4", sorted(Counter(sum(flags[i].values()) for i in g).items()))
    print("risk differences", [mean(flags[i][s] for i in groups[0]) -
                               mean(flags[i][s] for i in groups[1]) for s in data])
    for x, y in combinations(data, 2):
        u, v = [[flags[i][y]-flags[i][x] for i in g] for g in groups]
        print(x, y, [(a.count(1), a.count(-1)) for a in (u, v)],
              round(mean(u)-mean(v), 5), round(permutation(u, v), 6))


assert len(common) == 57 and Counter(arm.values()) == {"P": 30, "E": 29}
assert all(b > 0 for scores in data.values() for b, f in scores.values())
for s, scores in data.items():
    print(s, "all available (n, >=50%, >50%)")
    for c in "PE":
        vals = [(b, f) for i, (b, f) in scores.items() if arm[i] == c]
        print(c, len(vals), sum(2*f <= b for b, f in vals), sum(2*f < b for b, f in vals))
report(common)
report(common, True)


def gap(pct):
    def contrast(i):
        q, h, m, bdi = [int(100*(v[i][0]-v[i][1]) >= pct*v[i][0]) for v in data.values()]
        return (h+m-q-bdi)/2
    return (mean(contrast(i) for i in common if arm[i] == "P") -
            mean(contrast(i) for i in common if arm[i] == "E"))


sweep = [gap(p) for p in range(40, 61)]
print("clinician minus self-report treatment contrast, 40-60%", min(sweep), max(sweep), gap(50))

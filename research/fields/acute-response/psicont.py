import csv
from hashlib import sha256
from urllib.request import urlopen
from collections import Counter
from math import sqrt
from fractions import Fraction
from statistics import mean, variance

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

assert len(common) == 57
P, E = (sorted(i for i in common if arm[i] == a) for a in "PE")
assert (len(P), len(E)) == (28, 29)
assert all(b > 0 for scores in data.values() for b, f in scores.values())


def contrast(xs):
    q, h, m, b = xs
    return (h+m-q-b)/2


def compare(label, measure):
    # Compare arms within each scale. Half credit for a tie.
    rows = {i: [measure(*s[i]) for s in data.values()] for i in common}
    def wins(i, j):
        return [(x > y) + .5*(x == y) for x, y in zip(rows[i], rows[j])]
    pairs = [[wins(i, j) for j in E] for i in P]
    theta = [mean(col) for col in zip(*(pair for row in pairs for pair in row))]
    gaps = [[contrast(pair) for pair in row] for row in pairs]
    # Two-sample U-statistic variance via paired placement values.
    se = sqrt(variance(list(map(mean, gaps)))/len(P) +
              variance(list(map(mean, zip(*gaps))))/len(E))
    gap = contrast(theta)
    assert abs(gap-mean(map(mean, gaps))) < 1e-10
    print(label, [round(x*100, 2) for x in theta],
          "gap and normal CI", [round(x*100, 2) for x in (gap, gap-1.96*se, gap+1.96*se)])


compare("baseline lower", lambda b, f: -b)
compare("final lower", lambda b, f: -f)
compare("absolute change", lambda b, f: b-f)
compare("relative change", lambda b, f: Fraction(b-f, b))
compare("binary", lambda b, f: 2*f <= b)


def risks(fn):
    vals = {i: [fn(*s[i]) for s in data.values()] for i in common}
    p, e = [[mean(col) for col in zip(*(vals[i] for i in group))] for group in (P, E)]
    print("arm contrasts and difference",*[round(100*x, 3) for x in
          (contrast(p), contrast(e), contrast(p)-contrast(e))])


risks(lambda b, f: (b-f)/b)
risks(lambda b, f: max(0, (b-f)/b))
risks(lambda b, f: 2*f <= b)

def components(scores):
    # With two arm intercepts the common slope uses within-arm deviations.
    x, y = zip(*[scores[i] for i in P+E])
    def diff(values):
        return mean(values[:len(P)]) - mean(values[len(P):])

    def center(values):
        a, b = values[:len(P)], values[len(P):]
        return [v-mean(a) for v in a]+[v-mean(b) for v in b]

    xc, yc = center(x), center(y)
    slope = sum(a*b for a, b in zip(xc, yc))/sum(a*a for a in xc)
    print("baseline P-E, final E-P, change advantage, slope, adjusted advantage",
          *[round(v, 4) for v in (diff(x), -diff(y), diff(x)-diff(y), slope,
                                  slope*diff(x)-diff(y))])


for name, scores in data.items():
    print(name)
    components(scores)

# Average the response difference over all thresholds in (0, 1].
def above(t):
    def rate(group, s):
        return Fraction(sum(Fraction(s[i][0]-s[i][1], s[i][0]) >= t
                            for i in group), len(group))
    return contrast([rate(P, s)-rate(E, s) for s in data.values()])


knots = sorted({Fraction(0), Fraction(1)} | {
    Fraction(b-f, b) for s in data.values() for i, (b, f) in s.items()
    if i in common and 0 <= f < b})
area = sum((b-a)*above(b) for a, b in zip(knots, knots[1:]))
print("average across all cuts", float(area))
print("positive, zero, negative widths", [
    float(sum(b-a for a, b in zip(knots, knots[1:])
              if (above(b) > 0)-(above(b) < 0) == sign)) for sign in (1, 0, -1)])

for p in (10, 25, 40, 50, 60, 75, 90):
    print(p, round(100*float(above(Fraction(p, 100))), 3))


def positive_mean(group, s):
    return mean(max(Fraction(0), Fraction(s[i][0]-s[i][1], s[i][0])) for i in group)


assert area == contrast([positive_mean(P, s)-positive_mean(E, s) for s in data.values()])
assert above(Fraction(1, 2)) == Fraction(153, 812)

for threshold in (50, 75):
    print("counts", threshold, [[sum(100*(s[i][0]-s[i][1]) >= threshold*s[i][0]
                                    for i in group) for s in data.values()]
                                for group in (P, E)])

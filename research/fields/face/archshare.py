"""Aggregate comparisons from the two Howells releases. No records written."""
import csv
import hashlib
import subprocess
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import combinations

SHA = {
    "Howell": "5a873234fe295309365c02eb328ebb3220b8009b63f79e0803466c83f8a090b4",
    "HowellTest": "c269347f450e96ead013d0f6b1dbaf0724d77e72de68c139e8a20959cd107086",
}


def source(name, raw=False):
    data = subprocess.check_output(["curl", "-fsSL", "--retry", "2", "--max-time",
                                    "90", f"https://volweb.utk.edu/~auerbach/{name}.csv"])
    assert hashlib.sha256(data).hexdigest() == SHA[name]
    rows = csv.DictReader(data.decode("latin1").splitlines())
    for r in rows:
        if raw:
            yield r
            continue
        a, g, w = (int(r[k]) for k in ("SOS", "GLS", "XFB"))
        assert a > 0 and g >= 0 and w > 0
        yield r["Sex"], r.get("Population", ""), a, g, w


def score(row):
    _, _, a, g, w = row
    return Q(1000*(a+g), w)


def bounds(rows, n):
    values = sorted(r[2] for r in rows)
    assert len(values) >= n
    return Q(sum(values[:n]), n), Q(sum(values[-n:]), n)


def audit(rows, width=10):
    hi = [r for r in rows if abs(score(r)-149) <= width]
    lo = [r for r in rows if abs(score(r)-Q(999, 10)) <= width]
    print("window", width, "counts", len(hi), len(lo))
    if len(hi) >= 9 and len(lo) >= 13:
        a, b = bounds(hi, 9)
        c, d = bounds(lo, 13)
        print("arch mean gap limits", round(float(a-d), 3), round(float(b-c), 3))
    for mode in ("all", "sex", "sex+label", "sex+label+width"):
        counts = Counter()
        for h in hi:
            for l in lo:
                if mode != "all" and h[0] != l[0]:
                    continue
                if "label" in mode and (not h[1] or h[1] != l[1]):
                    continue
                if "width" in mode and h[4] != l[4]:
                    continue
                counts["total"] += 1
                counts["positive"] += h[2] > l[2]
                counts["equal"] += h[2] == l[2]
                counts["negative"] += h[2] < l[2]
                counts["scaled"] += h[2]*l[4] > l[2]*h[4]
                counts["midline"] += h[3] > l[3]
        if counts:
            print(mode, *(counts[k] for k in ("total", "positive", "equal", "negative", "scaled", "midline")))


def collisions(rows):
    groups = defaultdict(list)
    for sex, label, a, g, w in rows:
        groups[sex, label, w, a+g].append(a)
    pairs = [abs(a-b) for v in groups.values() for a, b in combinations(v, 2)]
    return len(pairs), sum(x > 0 for x in pairs), sum(x >= 2 for x in pairs), max(pairs)


if __name__ == "__main__":
    print("pairs total arch larger equal smaller scaled larger midline larger")
    for name in ("Howell",):
        rows = list(source(name))
        print(name, len(rows), "labels", len(set(r[1] for r in rows if r[1])))
        print("exact width and sum pairs, different, >=2, maximum", *collisions(rows))
        for width in (5, 10, 15):
            audit(rows, width)

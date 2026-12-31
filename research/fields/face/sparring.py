"""Aggregate video counts and sensitivity to the location mapping. See SPARRING.md."""
from collections import defaultdict
from fractions import Fraction as F
import hashlib
from pathlib import Path
import re
import sys

# Manual transcription, Fig 4.10. Rows in page order, top to bottom within row.
ZONES = ((279, 1092, 595, 61), (53, 203, 128, 14),
         (71, 236, 131, 23), (3, 26, 41, 3))
FRONT = sum(ZONES[0])
HIGH = sum(ZONES[0][:2])
LOW = FRONT-HIGH
TOTAL, LONG, DIRECT = 2960, 352, 831


def source(path):
    import pymupdf
    hashes = ("1f7030c980c67ce48af98910e80c0f7353d6c7920027a520b7d99e1fc04cc531",
              "555da9ef517f16b6e2c02b97963b91f8963da8fafee825f0ae5bfd410aa78c23")
    with pymupdf.open(path) as doc:
        table = " ".join(doc[82].get_text().split())
        for label, n in [("Definite + prolonged contact", TOTAL),
                         ("Definite head impact", TOTAL-LONG), ("Prolonged contact", LONG)]:
            assert re.search(re.escape(label)+r" (\d+)", table)[1] == str(n)
        for i, h in enumerate(hashes, 86):
            image, = doc[i].get_images()
            assert hashlib.sha256(doc.extract_image(image[0])["image"]).hexdigest() == h


def bounds():
    # Allow one extra event in upper, lower or elsewhere.
    for high, low in [(HIGH, LOW), (HIGH+1, LOW), (HIGH, LOW+1)]:
        for a in range(LONG+1):
            for b in range(LONG-a+1):
                yield F(high-a, high+low-a-b)


def witness(k):
    # Columns: frontal upper, frontal lower, all other or unallocated.
    rows = ((k, 500-k, 292), (1271-k, 56+k, 489), (10, 10, 19), (90, 90, 133))
    assert min(map(min, rows)) >= 0
    assert tuple(map(sum, zip(*rows))) == (HIGH, LOW, TOTAL-FRONT)
    direct, indirect, sustained, rest = map(sum, rows)
    assert direct+indirect == TOTAL-LONG and sustained+rest == LONG
    assert direct+sustained == DIRECT
    assert round(100*direct/(TOTAL-LONG)) == 30 and round(100*sustained/LONG) == 11
    return rows


def contrasts():
    groups = defaultdict(dict)
    for line in Path(__file__).with_name("transfer.txt").read_text().splitlines():
        if line.startswith("aim "):
            _, skull, patch, aim, n, upper, lower = line.split()
            group = groups[skull, patch]
            assert int(aim) not in group
            group[int(aim)] = F(upper)-F(lower)
    assert len(groups) == 8
    for key, group in groups.items():
        assert sorted(group) == list(range(-12, 13, 4))
        yield key, [group[h] for h in sorted(group)]


def scores(v, p):
    low, high = v[:5], v[5:]
    return [(1-p)*f(low)+p*f(high)
            for f in (min, lambda a: sum(a)/len(a), max)]


def ordered(v):
    # Assign heights from bottom to top. Preserve the observed four counts.
    blocks = (v[:2], v[2:5], v[5:6], v[6:])
    return [sum(n*f(block) for n, block in zip(reversed(ZONES[0]), blocks))
            / (FRONT*18) for f in (min, lambda a: sum(a)/len(a), max)]


def run():
    totals = list(map(sum, ZONES))
    assert totals == [2027, 398, 461, 73]
    print("mapped", sum(totals), "gap", TOTAL-sum(totals), "front", FRONT,
          "top+high", HIGH, "low+bottom", LOW)
    p = F(HIGH, FRONT)
    b = list(bounds())
    print("chart", float(p), "definite range", min(b), max(b))
    for k in (0, 500):
        print("hypothetical direct upper", k, witness(k))
    print("skull patch two-band min uniform max per path | first upper win of 500 | weight for parity | four-zone min uniform max")
    for key, v in contrasts():
        lo, avg, hi = scores(v, p)
        assert lo <= avg <= hi
        a, g = sum(v[:5])/5, sum(v[5:])/2
        assert g > a and g > 0
        threshold = max(F(0), -a/(g-a))
        first = next(k for k in range(501) if scores(v, F(k, 500))[1] > 0)
        print(*key, *(f"{float(x/18):.6f}" for x in (lo, avg, hi)),
              first, f"{float(threshold/(1-threshold)*LOW/HIGH):.4f}",
              *(f"{float(x):.6f}" for x in ordered(v)))


if __name__ == "__main__":
    if len(sys.argv) > 1:
        source(sys.argv[1])
    run()

"""Aggregate pairing of named fossils. See PNEUMA.md for matching decisions."""
import hashlib
import subprocess
from fractions import Fraction as Q
from itertools import combinations, product

import pymupdf
from archshare import source
from linked import workbook

URL = "https://pmc-oa-opendata.s3.amazonaws.com/PMC9586476.1/sciadv.abp9767_sm.pdf"
SHA = "f2ab9918a5bc2d0e6f42b71939e1a1ad97910376570919b37a17e8921d8e9839"
# Howells key, Table S3 name. Recent/early modern, Neandertal, other.
KEYS = (
    ("Djebel Irhoud 1", "Jebel Irhoud 1"),
    ("Cro Magnon 1", "Cro Magnon 1"),
    ("Abri Pataud", "Pataud"),
    ("Mladec 1", "Mladec 1"),
    ("La Chapelle", "La Chapelle aux Saints"),
    ("La Ferrassie I", "La Ferrassie 1"),
    ("Broken Hill I", "Broken Hill 1 NHMUK PA E 686"),
    ("Steinheim", "Steinheim"),
)
GROUP = (0, 0, 0, 0, 1, 1, 2, 2)


def sinuses():
    data = subprocess.check_output(["curl", "-fsSL", "--retry", "2", "--max-time", "90", URL])
    assert hashlib.sha256(data).hexdigest() == SHA
    with pymupdf.open(stream=data, filetype="pdf") as doc:
        table = " ".join(" ".join(doc[i].get_text().split()) for i in (108, 109))
        assert "Table S3." in doc[107].get_text()
    out = []
    for _, name in KEYS:
        assert table.count(name+" ") == 1
        fields = table.split(name+" ")[1].split()[:9]
        assert len(fields) == 9
        w, h, al, ar, sl, sr, ap, ap2, vol = map(Q, fields)
        assert min(map(Q, fields)) >= 0 and max(sl, sr) <= w
        out.append((vol, ap, w))
    return out


def brows(rows, casts):
    out = []
    for i, (name, _) in enumerate(KEYS):
        matches = [r for r in rows if r["Tribe"] == name]
        assert len(matches) == (2 if i in (4, 5) else 1)
        if i in (4, 5):
            matches = [r for r in matches if ("CAST" in r["Origin"]) == casts[i-4]]
        r, = matches
        out.append(tuple(Q(int(r[k])) for k in ("SOS", "GLS", "XFB")))
    return out


def counts(x, y, ids, within=None):
    out = [0, 0, 0]
    for i, j in combinations(ids, 2):
        if within is not None and (GROUP[i] == GROUP[j]) != within:
            continue
        d = (x[i]-x[j])*(y[i]-y[j])
        out[0 if d > 0 else 1 if d < 0 else 2] += 1
    return tuple(out)


def compare(b, s, label):
    a, g, f = zip(*b)
    v, ap, w = zip(*s)
    print(label, "same opposite tied")
    for title, x, y in (
        ("arch-volume", a, v), ("midline-volume", g, v),
        ("arch-depth", a, ap), ("arch-width", a, w),
        ("scaled", [a[i]/f[i] for i in range(8)], [v[i]/f[i]**3 for i in range(8)]),
    ):
        print(title, *counts(x, y, range(8)))
    for title, ids in (("modern_group", range(4)), ("other_four", range(4,8)),
                       ("drop_estimates", [0,1,2,3,4,6]), ("drop_absent", [0,1,2,4,5,6,7]),
                       ("drop_pataud", [0,1,3,4,5,6,7])):
        print(title, *counts(a, v, ids))
    for flag in (True, False):
        print("within" if flag else "between", *counts(a, v, range(8), flag))
    delta = [c-d for c,d,_ in (counts(a, v, set(range(8))-{i}) for i in range(8))]
    print("leave_one_margin", min(delta), max(delta))


def fixed(a, v, mm, pct):
    keep = [0, 0, 0]
    for i, j in combinations(range(len(a)), 2):
        if (abs(a[i]-a[j]) <= 2*mm or
                100*abs(v[i]-v[j]) <= pct*(v[i]+v[j])):
            keep[2] += 1
        else:
            keep[int((a[i]-a[j])*(v[i]-v[j]) < 0)] += 1
    return tuple(keep)


def orders(lo, hi, prefix=(), remaining=None):
    """Strict increasing orders realisable in closed intervals."""
    if remaining is None:
        remaining = set(range(len(lo)))
    if not remaining:
        yield prefix
        return
    ceiling = min(hi[i] for i in remaining)
    for i in sorted(remaining):
        if lo[i] < ceiling or (lo[i] == hi[i] and all(hi[j] > hi[i] for j in remaining-{i})):
            yield from orders(lo, hi, prefix+(i,), remaining-{i})


def masks(lo, hi):
    return [sum(1 << bit for bit,(i,j) in enumerate(combinations(range(len(lo)), 2))
                if order.index(i) < order.index(j)) for order in orders(lo, hi)]


def run():
    s = sinuses()
    rows = list(source("HowellTest", raw=True))
    other = workbook()
    for casts in product((False, True), repeat=2):
        b = brows(rows, casts)
        assert b == brows(other, casts)
        compare(b, s, "casts "+str(casts))
    b = brows(rows, (False, False))
    print("Irhoud minus CM1 arch, depth, width, volume",
          b[0][0]-b[1][0], float(s[0][1]-s[1][1]), float(s[0][2]-s[1][2]), s[0][0]-s[1][0])
    tied = [s[i][0] for i in range(8) if b[i][0] == 16]
    print("16 mm count and volume ratio", len(tied), round(float(max(tied)/min(tied)), 3))
    print("error mm pct forced_same forced_opposite unresolved")
    for mm, pct in product((0, 1, 2), (0, 10, 25)):
        print(mm, pct, *fixed([r[0] for r in b], [r[0] for r in s], mm, pct))
    a = [r[0] for r in b]
    v = [r[0] for r in s]
    print("error mm pct arch_orders volume_orders min_same max_same strict")
    for mm, pct in product((1, Q(101,100), 2), (10, 25)):
        x = masks([u-mm for u in a], [u+mm for u in a])
        y = masks([u*(100-pct) for u in v], [u*(100+pct) for u in v])
        c = [28-(i^j).bit_count() for i in x for j in y]
        print(mm, pct, len(x), len(y), min(c), max(c))


if __name__ == "__main__":
    run()

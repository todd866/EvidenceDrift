from hashlib import sha256
from zipfile import ZipFile
from pathlib import Path
from sys import argv
from collections import Counter
import xml.etree.ElementTree as ET

f = Path(argv[1])
assert (
    sha256(f.read_bytes()).hexdigest()
    == "ebece8265c8d98d9cf6f47db5bf33bef9250f1020c58e67909ad0dcd06e45a9c"
)
z = ZipFile(f)
strings = ["".join(s.itertext()) for s in ET.fromstring(z.read("xl/sharedStrings.xml"))]


def read(i):
    for row in ET.fromstring(z.read(f"xl/worksheets/sheet{i}.xml")).findall(
        ".//{*}row"
    ):
        out = {}
        for cell in row.findall("{*}c"):
            v = cell.findtext("{*}v")
            if v is not None:
                out[cell.get("r").rstrip("0123456789")] = (
                    strings[int(v)] if cell.get("t") == "s" else v
                )
        if out:
            yield out


h, *rows = read(2)

from scoregrid import possible, fill
from functools import lru_cache


def solve(g, n, mu, sd, n3, m3, s3):
    fixed = []
    third = []
    rest = []
    pairs = []
    for r in g:
        assert all(
            abs(float(r[k]) * 0.12 - round(float(r[k]) * 0.12)) < 1e-6
            for k in ("FU", "GB", "GI", "GP", "EF", "EX")
            if k in r
        )
        d = {k: round(float(r[k]) * 0.12) for k in ["FU", "GB", "GI", "GP"] if k in r}
        if not d:
            continue
        lo = -min(0, *d.values())
        hi = 12 - max(0, *d.values())
        if "EF" in r:
            b = round(float(r["EF"]) * 0.12)
            assert lo <= b <= hi and b + d["GP"] == round(float(r["EX"]) * 0.12)
            fixed.append(b)
            if "GI" in d:
                third.append(b + d["GI"])
        elif "GI" in d:
            pairs.append((lo, hi, d["GI"]))
        else:
            rest.append((lo, hi))
    assert len(fixed) + len(pairs) + len(rest) <= n
    rest += [(0, 12)] * (n - len(fixed) - len(pairs) - len(rest))
    assert len(third) + len(pairs) == n3
    pairs.sort(key=lambda x: x[2], reverse=True)
    rest.sort(key=lambda x: x[1])

    @lru_cache(None)
    def tail(i, s, q):
        if i == len(rest):
            return () if s == q == 0 else None
        if fill(len(rest) - i, 12, s, q) is None:
            return None
        a, b = rest[i]
        for x in range(a, min(b, s) + 1):
            r = tail(i + 1, s - x, q - x * x)
            if r is not None:
                return (x,) + r

    @lru_cache(None)
    def search(i, s, q, t, u):
        if s < 0 or q < s or t < 0 or u < t:
            return None
        if i == len(pairs):
            if t or u:
                return None
            return tail(0, s, q)
        if t < sum(a + d for a, b, d in pairs[i:]) or u < sum(
            (a + d) ** 2 for a, b, d in pairs[i:]
        ):
            return None
        a, b, d = pairs[i]
        for x in range(a, min(b, s) + 1):
            r = search(i + 1, s - x, q - x * x, t - x - d, u - (x + d) ** 2)
            if r is not None:
                return (x,) + r

    for t, u in possible(n3, 12, m3, s3, third):
        for s, q in possible(n, 12, mu, sd, fixed):
            w = search(
                0,
                s - sum(fixed),
                q - sum(x * x for x in fixed),
                t - sum(third),
                u - sum(x * x for x in third),
            )
            if w is not None:
                assert len(w) == len(pairs) + len(rest)
                assert all(
                    a <= v <= b
                    for (a, b), v in zip([(a, b) for a, b, d in pairs] + rest, w)
                )
                x = fixed + list(w)
                y = third + [v + d for v, (a, b, d) in zip(w, pairs)]
                for values, size, m, sdev in ((x, n, mu, sd), (y, n3, m3, s3)):
                    assert (
                        len(values) == size and min(values) >= 0 and max(values) <= 12
                    )
                    assert (
                        abs(mean(values) * 100 / 12 - m / 10) <= 0.050001
                        and abs(stdev(values) * 100 / 12 - sdev / 10) <= 0.050001
                    )
                print(
                    "compatible baseline and year 3, sums and squared sums", s, q, t, u
                )
                return
    raise AssertionError("no completion")


from statistics import mean, stdev

assert [h[k] for k in ["EF", "EX", "FU", "GB", "GI", "GP"]] == [
    "b_swallowing",
    "5Y_swallowing",
    "6M_swallowing_change",
    "1Y_swallowing_change",
    "3Y_swallowing_change",
    "5Y_swallowing_change",
]
assert len({r["A"] for r in rows}) == len(rows) == 568
assert all(("GP" in r) == ("EF" in r) == ("EX" in r) for r in rows)

for a, stats in [
    ("1", (217, 35, 99, 174, 102, 124)),
    ("2", (228, 33, 90, 193, 212, 131)),
]:
    solve([r for r in rows if r["C"] == a], *stats)
# Inputs: the pinned workbook and original and follow-up PMC article XML files.
from math import sqrt


def article(path, digest):
    data = Path(path).read_bytes()
    assert sha256(data).hexdigest() == digest
    root = ET.fromstring(data)
    assert "NCT03346109" in "".join(root.itertext())
    return root


original = article(
    argv[2], "b0f382c1ac68d7dac1c8351b2bad16df73c4870cd8627205f5066bb508a91079"
)
followup = article(
    argv[3], "0d3d944311811862430d4423f83b2b9afe245de57436b9d665bc95ace2a9cd80"
)


def table(index, name):
    return [
        cells
        for row in list(original.iter("table-wrap"))[index].iter("tr")
        if (cells := ["".join(z.itertext()) for z in row])[0] == name
    ]


assert table(2, "Swallowing")[0][1:3] == ["10.2 (12.4)", "21.2 (13.1)"]


def contrast(label, x, n, y, m):
    a = x / n
    b = y / m

    def wilson(p, n):
        z = 1.95996398454
        c = (p + z * z / (2 * n)) / (1 + z * z / n)
        r = z * sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / (1 + z * z / n)
        return c - r, c + r

    al, au = wilson(a, n)
    bl, bu = wilson(b, m)
    lower = a - b - sqrt((a - al) ** 2 + (bu - b) ** 2)
    upper = a - b + sqrt((au - a) ** 2 + (b - bl) ** 2)
    print(
        label,
        x,
        n,
        y,
        m,
        "difference and approximate interval (pp)",
        *[round(100 * t, 2) for t in (a - b, lower, upper)],
    )


for name, line, n, m, grades in [
    ("mucositis", table(1, "Mucositis")[0], 282, 282, [3]),
    ("late dysphagia", table(1, "Dysphagia")[1], 279, 280, [1, 2, 3]),
]:
    for grade in grades:
        total = lambda offset: sum(
            int(x.split()[0]) for x in line[offset + grade : offset + 5]
        )
        contrast((name, grade), total(0), n, total(5), m)
for grade in (1, 2, 3):
    g = [[int(r["CG"]) for r in rows if r["C"] == a and "CG" in r] for a in "12"]
    contrast(
        ("five-year dysphagia", grade),
        sum(x >= grade for x in g[0]),
        len(g[0]),
        sum(x >= grade for x in g[1]),
        len(g[1]),
    )

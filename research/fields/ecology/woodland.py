"""Fixed-size recognition experiment, Schöningen SI Tables S6, S7, S17, S18."""

from collections import defaultdict, Counter
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
import sys
import pymupdf


def extract(path):
    assert (
        sha256(path.read_bytes()).hexdigest()
        == "65393c2a026ed9b1dc0579adf0440ec420fbda9e0384cd9f9e6493d998a6b4a1"
    )
    rows = []
    # PDF page, ordinate window, mark grade, length and width/diameter columns
    with pymupdf.open(path) as doc:
        for i, p, lo, hi, x, y, z in [
            (0, 57, 125, 270, 83, 161, 189),
            (1, 58, 125, 198, 106, 232, 256),
            (2, 64, 110, 500, 89, 201, 227),
            (2, 65, 68, 73, 89, 201, 227),
            (3, 65, 258, 420, 135, 220, 248),
        ]:
            grid = defaultdict(dict)
            for a, b, _, _, w, *_ in doc[p - 1].get_text("words"):
                if lo <= b <= hi:
                    grid[round(b)][round(a)] = w
            for _, r in sorted(grid.items()):
                if r.get(x) in ("1", "2", "3"):
                    dims = [int(F(r[k].replace(",", ".")) * 10) for k in (y, z)]
                    rows.append((i, int(r[x]), *dims))
    assert Counter(t for t, *_ in rows) == {0: 8, 1: 6, 2: 24, 3: 11}
    return rows


def dp(rows, k, weight):
    # State is number chosen, set of classes, count from first two classes.
    d = {(0, 0, 0): 1}
    for r in rows:
        t = r[0]
        w = weight(r)
        e = d.copy()
        for (n, mask, h), v in d.items():
            if n < k:
                a = (n + 1, mask | (1 << t), h + (t < 2))
                e[a] = e.get(a, 0) + w * v
        d = e
    return {(m, h): v for (n, m, h), v in d.items() if n == k}


def stats(rows, k, weight):
    d = dp(rows, k, weight)
    total = sum(d.values())

    def expected(f):
        return F(sum(v * f(m, h) for (m, h), v in d.items()), total)

    return (
        expected(lambda m, h: h),
        expected(lambda m, h: 2 * h > k),
        expected(lambda m, h: m == 15),
        expected(lambda m, h: not m & 4),
        expected(lambda m, h: m == 15 and 2 * h > k),
    )


def main(path):
    rows = extract(path)
    print("counts in order: spear double-pointed pointed-split round-ended")
    for title, pred in [
        ("all", lambda r: True),
        ("definite", lambda r: r[1] == 1),
        ("length>=40cm", lambda r: r[2] >= 400),
        ("width or diameter>=2cm", lambda r: r[3] >= 20),
    ]:
        print(title, *[sum(pred(r) for r in rows if r[0] == t) for t in range(4)])
    print(
        "pool, k, odds | expected hunting forms, P(strict majority), P(all four), P(no pointed split), P(all four and majority)"
    )
    for name, pool in [("all", rows), ("definite", [r for r in rows if r[1] == 1])]:
        for k in (6, 12, 18):
            for label, w in [
                ("equal", lambda r: 1),
                ("length", lambda r: r[2]),
                ("width", lambda r: r[3]),
                ("inverse length", lambda r: F(1, r[2])),
            ]:
                print(name, k, label, *[f"{float(x):.7g}" for x in stats(pool, k, w)])


if __name__ == "__main__":
    main(Path(sys.argv[1]))

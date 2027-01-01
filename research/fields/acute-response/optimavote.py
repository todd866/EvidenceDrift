"""Exact synthetic certificates for JNCI djw050 Tables 3–5, never participant records."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, product

# X missing, 0 low/intermediate, 1 high. Table 5 order.
# Synthetic counts found by constraint search. No claims about actual allocations.
certificates = [
    "X111X=1 0X0XX=1 0X0X0=1 00X11=1 000XX=11 000X0=17 000X1=2 0000X=4 00000=93 00001=11 00011=12 001XX=7 001X1=3 00100=18 00101=6 0011X=2 01000=17 01001=2 01011=6 01100=13 01101=9 01110=1 01111=10 1X110=1 100X0=1 1000X=2 1001X=1 10011=2 101X1=1 10110=2 11X11=3 111X0=1 11101=10 1111X=2 11110=2 11111=26",
    "X111X=1 0X0XX=1 0X0X0=1 00X11=1 000XX=11 000X0=17 000X1=2 0000X=4 00000=93 00001=13 00011=12 001XX=7 001X1=3 00100=18 00101=4 0011X=2 01000=15 01001=2 01011=6 01100=15 01101=9 01110=1 01111=10 1X110=1 100X0=1 1000X=2 1001X=1 101X1=1 10110=2 10111=2 11X11=3 11010=2 111X0=1 11101=10 1111X=2 11111=26",
    "X1001=1 0X101=2 000XX=14 000X0=14 000X1=3 0000X=4 00000=93 00001=12 0001X=1 00010=6 00011=8 001XX=1 0010X=2 00100=18 00101=6 0011X=1 00111=4 01X1X=1 01000=13 01001=4 01011=4 011X0=4 01100=13 01101=9 01111=10 1X010=1 10XX1=1 10X0X=2 10100=2 10111=4 110XX=1 11000=1 11011=3 111XX=1 111X0=2 111X1=4 11101=3 1111X=3 11111=26",
]


def check(s):
    table = Counter()
    for token in s.split():
        p, num = token.split("=")
        assert len(p) == 5 and set(p) <= set("X01") and p not in table and int(num) > 0
        table[p] = int(num)

    def count(f):
        return sum(v for p, v in table.items() if f(p))

    assert table.total() == 302 and table["11111"] == 26 and table["00000"] == 93
    assert [count(lambda p: p[i] == "1") for i in range(5)] == [54, 103, 115, 72, 104]
    for label, row in zip(
        ["X", 1, 2, 3, 4, 5],
        [
            [1, 3, 4, 45, 31],
            [13, 18, 25, 10, 17],
            [31, 33, 34, 25, 27],
            [54, 52, 47, 36, 33],
            [84, 77, 73, 67, 75],
            [119] * 5,
        ],
        strict=True,
    ):
        assert [
            count(lambda p: ("X" if p[i] == "X" else p.count(p[i])) == label)
            for i in range(5)
        ] == row
    margins = []
    for (i, j), k in zip(
        combinations(range(5), 2), [44, 40, 53, 40, 53, 39, 43, 33, 42, 60], strict=True
    ):
        cells = [count(lambda p: (p[i], p[j]) == q) for q in product("01X", repeat=2)]
        margins.append(cells)
        a, b, _, c, d, *_ = cells
        n = a + b + c + d
        pe = Fraction((a + b) * (a + c) + (d + c) * (d + b), n * n)
        kap = (Fraction(a + d, n) - pe) / (1 - pe)
        assert abs(kap - Fraction(k, 100)) < Fraction(1, 200)
    complete = count(lambda p: "X" not in p)
    assert 236 <= complete <= 247
    mixed = lambda p: "0" in p and "1" in p
    assert count(mixed) == 143
    three = count(lambda p: mixed(p[:3]))
    votes = tuple(
        count(
            lambda p: "X" not in p and (p[:3].count("1") >= 2, p.count("1") >= 3) == v
        )
        for v in product([False, True], repeat=2)
    )
    print("complete, three mixed, (LL,LH,HL,HH)", complete, three, votes)
    return margins, {p: n for p, n in table.items() if "X" in p}, three, votes


a, b, c = map(check, certificates)
assert a[:2] == b[:2]
assert (a[2], b[2], c[2]) == (103, 103, 108)
assert a[3] == (159, 8, 13, 60)
assert b[3] == (157, 6, 15, 62)

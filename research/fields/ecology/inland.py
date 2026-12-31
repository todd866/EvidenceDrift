"""Bushman Rock Shelter Table 8 versus Blombos Table 1 and S1."""

from itertools import combinations
from fractions import Fraction as F
import stays

# Unit, large, small, printed total, cores, blades, bladelets
ROWS = [
    ("GIG", 47, 354, 448, 0, 11, 7),
    ("GINA", 75, 536, 686, 0, 11, 15),
    ("GINIUS", 22, 214, 258, 0, 6, 10),
    ("GIPSY", 132, 944, 1208, 0, 28, 26),
    ("GIRO", 218, 1705, 2141, 0, 50, 48),
    ("GISEL", 298, 1603, 2199, 3, 60, 41),
    ("GIVEN", 301, 1272, 1874, 2, 40, 93),
    ("GIX", 52, 377, 481, 0, 11, 16),
    ("GO", 62, 1346, 1470, 2, 2, 1),
    ("GODOT", 74, 1337, 1485, 1, 9, 0),
    ("GONZO", 120, 1014, 1254, 0, 17, 1),
    ("GOTLIB", 185, 1171, 1541, 1, 37, 30),
]


def counts(rows):
    return tuple(map(sum, zip(*(r[1:] for r in rows))))


def score(rows, base):
    large, small, _, cores, *_ = counts(rows)
    return F(small, large) > base[0], F(cores, large) < base[1]


def report():
    l, s, t, c, b, d = counts(ROWS)
    print(
        "large small printed combined cores blades bladelets", l, s, t, l + s, c, b, d
    )
    print(
        "printed minus combined equals large",
        sum(r[3] - r[1] - r[2] == r[1] for r in ROWS),
    )
    base = stays.rates(stays.pool(stays.CI))
    print("site small/large cores/100")
    for name, x, y in [("interior", F(s, l), F(c, l)), ("Cape", *base[:2])]:
        print(name, f"{float(x):.3f}", f"{float(y * 100):.3f}")
    print("first small count removed to erase excess", s - int(l * base[0]))
    print("k, subsets, higher small ratio, lower core share, both")
    for k in range(1, 13):
        pairs = [score(rows, base) for rows in combinations(ROWS, k)]
        print(
            k,
            len(pairs),
            sum(x for x, y in pairs),
            sum(y for x, y in pairs),
            sum(x and y for x, y in pairs),
        )
    print(
        "individual Cape layer, inland units with higher small ratio, lower core share, both"
    )
    for name in stays.CI:
        pairs = [score([r], stays.rates(stays.DATA[name])) for r in ROWS]
        print(
            name,
            sum(x for x, y in pairs),
            sum(y for x, y in pairs),
            sum(x and y for x, y in pairs),
        )


if __name__ == "__main__":
    report()

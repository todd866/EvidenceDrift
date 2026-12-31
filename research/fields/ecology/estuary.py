"""Klasies C1, Brenner et al., Tables 2, 5, 6, 7. Exact fractions."""

from fractions import Fraction as F
from itertools import product
from stays import pool, DATA

# Decilitres, shell centigrams, large lithics, small lithics, Table 5 lithics
C1 = {
    "SMONE": (220, 198730, 284, 803, 1087),
    "BOS12": (95, 99994, 156, 311, 467),
    "BOS3": (273, 36221, 317, 1684, 1684),
    "SBLS": (85, 36560, 199, 2276, 2475),
}


def merge(keys):
    return tuple(map(sum, zip(*(C1[k] for k in keys))))


def metrics(row):
    v, s, l, c, t = row
    return F(s, 10 * v), F(10 * t, v), F(10 * (l + c), v), F(10 * l, v), F(s, 100 * l)


def comparison(bbc_volume=1140):
    large, small, *_ = pool(DATA)
    v, s, l, c, t = merge(("SMONE", "BOS12"))
    return (
        F(10 * t * bbc_volume, v * large),
        F(10 * l * bbc_volume, v * large),
        F(10 * (l + c) * bbc_volume, v * (large + small)),
        F(v * large, 10 * l),
    )


def extreme():
    # Allow either summary mass (kg rounded to .01) or detailed mass.
    alt = (190000, 100000, 60000, 37000)
    ranges = [(F(s, l), F(x, l)) for (_, s, l, _, _), x in zip(C1.values(), alt)]
    return min(
        a / b for u, d in product(ranges[:2], ranges[2:]) for a, b in product(u, d)
    )


def show(xs):
    return " ".join(f"{float(x):.4f}" for x in xs)


def main():
    bos = merge(("BOS12", "BOS3"))
    print(
        "BOS combined shell g/L | T5 stones/L | T6 stones/L | large/L | shell g/large"
    )
    print(show(metrics(bos)))
    print(
        "SMONE/BOS and SMONE/SBLS shell per large",
        show(metrics(C1["SMONE"])[4] / metrics(r)[4] for r in (bos, C1["SBLS"])),
    )
    print("shell g/L | T5 stones/L | T6 stones/L | large/L | shell g/large")
    names = list(C1)
    u, d = merge(names[:2]), merge(names[2:])
    for name, row in list(C1.items()) + [("upper", u), ("lower", d)]:
        print(name, show(metrics(row)))
    print("upper/lower", show(x / y for x, y in zip(metrics(u), metrics(d))))
    print(
        "small share of lower minus upper stone density gap",
        show(
            [
                (F(d[3], d[0]) - F(u[3], u[0]))
                / (F(d[2] + d[3], d[0]) - F(u[2] + u[3], u[0]))
            ]
        ),
    )
    print("smallest upper/lower shell per large across T2 and T7", show([extreme()]))
    print("Blombos >2cm and small", *pool(DATA)[:2])
    print(
        "upper/Blombos conditional: mixed large all | tie volume L", show(comparison())
    )
    print(
        "tie thickness cm over five 0.25 m2 squares",
        show([comparison()[-1] * F(2, 25)]),
    )
    print(
        "upper/Blombos large at 150 250 500 L",
        show(comparison(v)[1] for v in (150, 250, 500)),
    )


if __name__ == "__main__":
    main()

"""Published Galilee aggregate counts. No inferred family links."""

from fractions import Fraction as F
from math import comb


def exact(a, n, b, m):
    total = a + b
    mass = {
        i: comb(n, i) * comb(m, total - i)
        for i in range(max(0, total - m), min(total, n) + 1)
    }
    denom = comb(n + m, total)
    return F(sum(v for i, v in mass.items() if i >= a), denom), F(
        sum(v for v in mass.values() if v <= mass[a]), denom
    )


def overlap(n, a, b):
    return max(0, a + b - n), min(a, b)


def paths(fathers, sons, matches):
    # Units of one father and one adult son per line. Same count of fisher sons.
    return matches, fathers - matches, sons - matches


def main():
    # Tables 5.5 and 5.6, printed category order. First cell is independence.
    for name, n, codes in [
        ("fishing", 27, [16, 1, 2, 7, 12, 8, 0, 0, 1, 0, 8, 9, 4, 0, 0, 0]),
        ("mill", 29, [0, 1, 0, 5, 4, 7, 2, 3, 0, 5, 0, 0, 0, 1, 5, 4]),
        (
            "fish training",
            27,
            [19, 1, 15, 1, 9, 10, 4, 3, 0, 2, 1, 3, 1, 0, 0, 6, 1, 0],
        ),
        (
            "factory training",
            34,
            [0, 5, 10, 14, 9, 8, 11, 1, 8, 1, 0, 0, 0, 1, 3, 1, 0, 1],
        ),
    ]:
        print(
            name,
            "independence mentions / respondents / code sum",
            codes[0],
            n,
            sum(codes),
        )
    mentions = (12, 5, 3, 2, 1, 1, 1, 1)
    print(
        "teacher mentions, father, explicitly named kin",
        sum(mentions),
        mentions[0],
        sum(mentions) - 8,
    )
    print("possible common rows if unique", overlap(30, 12, 14))
    print(
        "table | shares | difference pp | Fisher upper and probability-ordered two-sided"
    )
    for title, a, n, b, m in [
        ("6.2 exact trade", 14, 30, 5, 27),
        ("6.2 include other factory", 14, 30, 12, 27),
        ("6.7 stated", 12, 23, 1, 21),
        ("6.7 omit choice", 12, 14, 1, 9),
    ]:
        print(
            title,
            f"{a}/{n} {b}/{m}",
            f"{100 * (a / n - b / m):.3f}",
            *[f"{float(x):.7f}" for x in exact(a, n, b, m)],
        )
    print(
        "6.7 possible gap pp assigning 9 and 12 choice responses",
        *[f"{100 * x:.3f}" for x in (F(12, 23) - F(13, 21), F(21, 23) - F(1, 21))],
    )
    print(
        "6.7 minimum gap pp respecting two explicit factory exclusions",
        f"{100 * (F(12, 23) - F(11, 21)):.3f}",
    )
    print(
        "common choice probability endpoints",
        *[f"{100 * (F(12 + 9 * p, 23) - F(1 + 12 * p, 21)):.3f}" for p in (0, 1)],
    )
    print("fishing fathers | stay exit enter | retention")
    for f in (15, 30, 60):
        print(f, *paths(f, 30, 14), f"{14 / f:.4f}")
    print("equal retention requires fishing/mill growth ratio", F(5, 27) / F(14, 30))
    print("1943 to 1970 local textile job ratio", f"{278 / 953:.4f}")


if __name__ == "__main__":
    main()

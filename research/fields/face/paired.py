"""Reanalyse published percentages only. DOI 10.1016/j.annemergmed.2020.03.020."""

from itertools import product
from math import comb, erfc, sqrt
from fractions import Fraction as Q


def recover(pct, n=78):
    (x,) = [x for x in range(n + 1) if abs(100 * x - pct * n) * 2 < n]
    return x


def overlaps(a, b, n):
    return range(max(a + b - n, 0), min(a, b) + 1)


def exact(x, y):
    # Discordant pairs under exchangeability.
    return min(
        Q(1), Q(2 * sum(comb(x + y, i) for i in range(min(x, y) + 1)), 2 ** (x + y))
    )


def same_face(a, b, f, g, n):
    # k pairs with both faces injured, x and y with the site in these pairs
    for k in overlaps(f, g, n):
        if k:
            for x, y in product(overlaps(k, a, f), overlaps(k, b, g)):
                yield k, x - y


def main():
    (f, g), (o, c), (oz, cz), (h, j) = [
        tuple(map(recover, row)) for row in [(60, 28), (22, 9), (22, 9), (22, 3)]
    ]
    assert (o, c) == (oz, cz)
    print("extra zygoma outside orbit", oz - o, cz - c)
    for label, a, b in [("face", f, g), ("left orbit", o, c), ("left cheek", h, j)]:
        print(label, a, b, "of 78")
        ps = [exact(a - k, b - k) for k in overlaps(a, b, 78)]
        print("paired exact p range", f"{float(min(ps)):.8f}", f"{float(max(ps)):.8f}")
        if label == "left orbit":
            for method in ["exact", "normal", "corrected"]:
                possible = []
                for k in overlaps(a, b, 78):
                    p = (
                        float(exact(a - k, b - k))
                        if method == "exact"
                        else erfc(
                            (a - b - int(method == "corrected"))
                            / sqrt(2 * (a + b - 2 * k))
                        )
                    )
                    if 0.025 <= p < 0.035:
                        possible.append(k)
                print(method, "both orbital if p rounds to .03", possible)
                for l in possible:
                    # At maximum face overlap, all seven fall orbital sites are retained.
                    print("gap with 22 face pairs", l - b, a - b)
        if label == "face":
            continue
        print("within face", Q(a, f), Q(b, g))
        base = Q(b, g) * Q(f - g, 78)
        local = Q(f, 78) * (Q(a, f) - Q(b, g))
        assert base + local == Q(a - b, 78)
        print(
            "percentage points total, face frequency, site share",
            *[round(float(x * 100), 3) for x in (base + local, base, local)],
        )
        print(
            "reverse reference",
            *[
                round(float(x * 100), 3)
                for x in (Q(a, f) * Q(f - g, 78), Q(g, 78) * (Q(a, f) - Q(b, g)))
            ],
        )
        rows = list(same_face(a, b, f, g, 78))
        for k in (1, 10, 20, 22):
            gaps = [v for count, v in rows if count == k]
            print("both face", k, "site count difference", min(gaps), max(gaps))
    print(
        "hand/fist with left orbital site among 100",
        min(overlaps(o, 62, 100)),
        max(overlaps(o, 62, 100)),
    )
    print("supra-orbit count difference", -c, o)


if __name__ == "__main__":
    main()

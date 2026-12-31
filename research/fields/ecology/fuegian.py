"""Aggregate sensitivity analysis. Flensborg & Suby 2020, pp. 44-49."""

from fractions import Fraction
from math import comb


def fisher(x, n, y, m):
    """Two-sided Fisher test by probability ordering, exact ties included."""
    k = x + y
    mass = [comb(n, i) * comb(m, k - i) for i in range(k + 1)]
    return Fraction(sum(v for v in mass if v <= mass[x]), comb(n + m, k))


# Each region: total, adults (including unspecified), any trauma, narrower
# violence, broader violence. Added adults matched to Table 2 by site/source.
FULL = ((41, 21, 7, 2, 2), (33, 23, 6, 4, 5), (52, 39, 2, 0, 0))
EXTRA = ((1, 1, 1, 0, 0), (4, 4, 4, 3, 4), (2, 2, 2, 0, 0))


def subtract(full, extra):
    return tuple(
        tuple(x - y for x, y in zip(a, b, strict=True))
        for a, b in zip(full, extra, strict=True)
    )


def all_north(k, odds):
    # Condition on k recorded cases. Common odds ratio for a north vs south report.
    w = [comb(33, i) * comb(52, k - i) * odds**i for i in range(k + 1)]
    return w[-1] / sum(w)


def report():
    print(
        "basis denominator outcome mainland north south N-S percentage points two-sided Fisher"
    )
    for basis, rows in [("full", FULL), ("minus7", subtract(FULL, EXTRA))]:
        for d in [0, 1]:
            for j, label in enumerate(["any", "narrow", "broad"], 2):
                counts = [(r[j], r[d]) for r in rows]
                (x, n), (y, m) = counts[1:]
                print(
                    basis,
                    ["all", "adult"][d],
                    label,
                    *(f"{a}/{b}" for a, b in counts),
                    f"{100 * (x / n - y / m):.2f}",
                    f"{float(fisher(x, n, y, m)):.5f}",
                )
    print("north/south report odds ratio, P(all north | four), P(all north | five)")
    for r in (1, 1.5, 2, 3, 4):
        print(r, *(f"{all_north(k, r):.5f}" for k in (4, 5)))
    print("fixed denominators: north cases, southern reclassifications, Fisher")
    for x in (4, 5):
        for y in range(3):
            print(x, y, f"{float(fisher(x, 33, y, 52)):.5f}")
    print("south zero: one-sided 95% upper on report probability, iid assumption")
    for n in (52, 39):
        print(n, f"{1 - 0.05 ** (1 / n):.4f}")


if __name__ == "__main__":
    report()

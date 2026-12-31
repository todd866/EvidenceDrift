"""Recount 2020 SBLS aggregates. No artefact measurements are imputed."""

from fractions import Fraction as F
from itertools import product
from estuary import C1, metrics

# Table 3, decilitres and count, A1 through C3 row order
squares = (
    (8, 594),
    (50, 797),
    (20, 309),
    (43, 1021),
    (90, 1234),
    (20, 902),
    (35, 432),
    (20, 356),
    (40, 882),
)


def density(rows, extra=0):
    return F(10 * (sum(n for v, n in rows) + extra), sum(v for v, n in rows))


def layouts(unassigned=0):
    # Table 20: all nonempty memberships in the printed intervals.
    # A arrow, D dart, J javelin, S stabbing. Intermediate and thrust exclusive.
    for ad, adj, dj, js in product(range(8), repeat=4):
        a = 9 - ad - adj
        j = 7 - adj - dj - js
        s = 14 - js
        if min(a, j, s) < 0 or ad + adj + dj != 7:
            continue
        row = (a, ad, adj, dj, j, js, s, 8, 1)
        if sum(row) + unassigned == 35:
            yield row


def report(rows):
    print("allocations", len(rows))
    for label, values in [
        ("ranged bands only", [sum(r[:5]) for r in rows]),
        ("both families", [r[5] for r in rows]),
        ("any ranged band", [sum(r[:6]) for r in rows]),
        ("multiple bands", [r[1] + r[2] + r[3] + r[5] for r in rows]),
    ]:
        print(label, min(values), max(values))


def plot_bounds(error):
    # Fig 4.12. Read centres on embedded 759 x 1027 chart.
    # Ranks 12 to 16. Zero at y=998, 360 at y=147. Error covers
    # centre reading and calibration together in equivalent pixels.
    ys = (857, 804, 802, 783, 776)

    def count(limit, shift):
        return 11 + sum(360 * (998 - y + shift) <= limit * 851 for y in ys)

    return [(count(limit, error), count(limit, -error)) for limit in (80, 90)]


def main():
    for e in (2, 4):
        print("figure error px", e, "ranks at or below 80, 90", plot_bounds(e))
    print("35 covered")
    report(list(layouts()))
    print("allow unassigned")
    report([r for u in range(36) for r in layouts(u)])
    print("fractured points, event rows", 45 - 18, 47 - 18)
    print("stepped, spin-off or burination: minimum maximum distinct", 11 - 2, 11)
    print("retouch only + both", 72 + 27, "of", 891)
    print(
        "count from squares, including nine outside single squares",
        sum(n for v, n in squares) + 9,
    )
    print("pieces/L, nine squares", *[f"{float(density([r])):.1f}" for r in squares])
    print(
        "sum rates, pooled assigned, pooled all, pooled large",
        *[
            f"{float(x):.3f}"
            for x in (
                sum(density([r]) for r in squares),
                density(squares),
                density(squares, 9),
                F(8910, 326),
            )
        ],
    )
    loo = [density(squares[:i] + squares[i + 1 :]) for i in range(9)]
    print(
        "omit one assigned square", *[f"{float(x):.3f}" for x in (min(loo), max(loo))]
    )
    print(
        "prior C1 all and large per litre",
        *[f"{float(x):.3f}" for x in metrics(C1["SBLS"])[2:4]],
    )


if __name__ == "__main__":
    main()

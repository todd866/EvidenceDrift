"""Aggregate noncommercial research, Jorgensen 1980 via D-PLACE WNAI
v3.2, doi:10.5281/zenodo.17602055, CC BY-NC 4.0.
"""

from collections import Counter, defaultdict
from itertools import permutations
from feuds import read, ALL, NORTH, CAL, COAST


def records():
    rows = defaultdict(dict)
    keys = (*range(338, 344), 271, 352, 353, 361)
    for r in read(
        "data", "701282700c3d57131c6c01a0f3112c7fb76e05b77596d801614ec5b6ac773316"
    ):
        k = int(r["Var_ID"][4:])
        if k in keys:
            i = int(r["Soc_ID"][4:])
            v = r["Code_ID"].split("-")[-1]
            assert k not in rows[i]
            rows[i][k] = None if v == "NA" else int(v)
    assert sorted(rows) == ALL and all(len(r) == len(keys) for r in rows.values())
    return rows


def profile(r, med=False):
    return "".join(
        "?" if r[k] is None else str(int(r[k] >= threshold))
        for k, threshold in enumerate((2, 2, 2, 3, 3, 2 if med else 3), 338)
    )


def edits(p, order):
    cost = best = p.count("1")
    for j in order:
        cost += (p[j] == "0") - (p[j] == "1")
        best = min(cost, best)
    return best


def fit(rows):
    counts = Counter(rows)
    for order in permutations(range(len(rows[0]))):
        costs = [(edits(p, order), n) for p, n in counts.items()]
        yield sum(n for c, n in costs if c), sum(n * c for c, n in costs), order


def main():
    d = records()
    for label, ids in [
        ("all", ALL),
        ("north", NORTH),
        ("California", CAL),
        ("both", COAST),
        ("both owned", [i for i in COAST if 2 <= (d[i][271] or 0) <= 10]),
    ]:
        for med, complete in [(False, False), (False, True), (True, False)]:
            rows = [profile(d[i], med) for i in ids]
            if complete:
                rows = [p for p in rows if "?" not in p]
            scores = list(fit(rows))
            print(
                label,
                "med",
                int(med),
                "complete only",
                int(complete),
                "n",
                len(rows),
                "cells",
                sum(len(p) - p.count("?") for p in rows),
            )
            for j, metric in enumerate(("rows", "cells")):
                low = min(s[j] for s in scores)
                orders = [
                    "".join("DFALTP"[i] for i in o) for *s, o in scores if s[j] == low
                ]
                print(metric, low, len(orders), "orders, first", orders[0])
            if not (med or complete):
                print(
                    "D without P, P without D",
                    *[sum(p[0] + p[-1] == pair for p in rows) for pair in ("10", "01")],
                )
    for name, ids in [("north", NORTH), ("California", CAL)]:
        print(name)
        for group in (1, 2, 3):
            subset = [d[i] for i in ids if min(d[i][343] or 0, 3) == group]
            for restricted in (False, True):
                pool = [
                    r
                    for r in subset
                    if not restricted
                    or (profile(r)[:5] == "00000" and 2 <= (r[271] or 0) <= 10)
                ]
                print(
                    "settlement",
                    group,
                    "owned and zero first five",
                    int(restricted),
                    "N",
                    len(pool),
                    end=" ",
                )
                for k, yes in [
                    (352, lambda v: v > 1),
                    (353, lambda v: 2 <= v <= 4),
                    (361, lambda v: v == 3),
                ]:
                    vs = [r[k] for r in pool if r[k] is not None]
                    print(
                        k, f"{sum(map(yes, vs))}/{len(vs)}", end=" " if k != 361 else ""
                    )
                print()

    # Require the specific ownership form to occur in both regions.
    groups = [
        [
            d[i]
            for i in ids
            if d[i][343] == 2
            and profile(d[i]) == "000000"
            and 2 <= (d[i][271] or 0) <= 10
        ]
        for ids in (NORTH, CAL)
    ]
    shared = set.intersection(*[{r[271] for r in g} for g in groups])
    for key in sorted(shared):
        for g in groups:
            values = [r[361] for r in g if r[271] == key]
            print(
                "shared form",
                key,
                "frequent, missing, total",
                values.count(3),
                values.count(None),
                len(values),
            )


if __name__ == "__main__":
    main()

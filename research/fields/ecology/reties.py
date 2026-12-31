"""Persistence of directed reports and sensitivity to family substitutions."""

import sys
from collections import Counter
from itertools import permutations
from random import Random
from statistics import median

from friends import wave


def swaps(edges, allowed, rng, count):
    # Every proposal has an equally likely reverse. Invalid draws stay put.
    live = set(edges)
    rows = sorted(live)
    assert live <= allowed and len(rows) >= 2
    accepted = 0
    for _ in range(count):
        i = rng.randrange(len(rows))
        j = rng.randrange(len(rows) - 1)
        if j >= i:
            j += 1
        a, b = rows[i]
        c, d = rows[j]
        p, q = (a, d), (c, b)
        if p in live or q in live or p not in allowed or q not in allowed:
            continue
        live.remove(rows[i])
        live.remove(rows[j])
        live.update((p, q))
        rows[i], rows[j] = p, q
        accepted += 1
    assert all(
        Counter(x[k] for x in live) == Counter(x[k] for x in edges) for k in (0, 1)
    )
    return live, accepted


def coverage(first, later, kin):
    # With a bit mask per nominator, check all allowed forms of substitution.
    ids = sorted({z for pair in first | later | kin for z in pair})
    bit = {x: 1 << i for i, x in enumerate(ids)}
    family = dict(bit)
    names = dict.fromkeys(ids, 0)
    for i, j in kin:
        family[i] |= bit[j]
    for i, j in later:
        names[i] |= bit[j]
    circle = names.copy()
    for i, j in kin:
        circle[i] |= names[j]
    absent = first - later
    return (
        len(first & later),
        len(absent),
        sum(bool(names[i] & family[j]) for i, j in absent),
        sum(bool(circle[i] & bit[j]) for i, j in absent),
        sum(bool(circle[i] & family[j]) for i, j in absent),
    )


def simulation(first, middle, later, allowed, kin):
    fixed = later - allowed
    variable = later & allowed
    print("observed", *coverage(first, later, kin))
    print(
        "simulated rows: direct, present all three, back after gap, helper-side %, sender-side %, either-side %"
    )
    for seed in range(3):
        rng = Random(704 + seed)
        state, _ = swaps(variable, allowed, rng, 50 * len(variable))
        rates = []
        total = 0
        for _ in range(200):
            state, n = swaps(state, allowed, rng, 3 * len(variable))
            total += n
            direct, missing, right, left, either = coverage(first, fixed | state, kin)
            rates.append(
                (
                    direct,
                    len(first & middle & state),
                    len((first - middle) & state),
                    100 * right / missing,
                    100 * left / missing,
                    100 * either / missing,
                )
            )
        print(
            "chain",
            seed,
            "accept%",
            round(100 * total / (600 * len(variable)), 2),
            "10th median 90th",
        )
        for col in zip(*rates, strict=True):
            ordered = sorted(col)
            print(*(f"{v:.2f}" for v in (ordered[19], median(col), ordered[179])))


def report(root):
    data = [wave(year, root) for year in (2009, 2014, 2017)]
    r = set.intersection(*(d[0] for d in data))
    pairs = set(permutations(r, 2))
    kin = [d[3] & pairs for d in data]
    ever = set.union(*kin)
    common = set.intersection(*kin)
    outside = pairs - ever
    print(
        "people, ordered pairs, ever kin, always kin",
        len(r),
        len(pairs),
        len(ever),
        len(common),
    )
    for col, name in [(1, "support"), (2, "work")]:
        a, b, c = [d[col] & pairs for d in data]
        print(name, "scope 09 14 17 09+14 14+17 09+17 all senders-all helpers-all")
        for label, subset in [
            ("outside", outside),
            ("ever", ever),
            ("always", common),
            ("total", pairs),
        ]:
            triple = subset & a & b & c
            print(
                label,
                *(
                    len(subset & edges)
                    for edges in (a, b, c, a & b, b & c, a & c, triple)
                ),
                len({i for i, j in triple}),
                len({j for i, j in triple}),
            )
        print(
            "09 to 17, direct missing relative-of-helper relative-of-sender either-or-both"
        )
        simulation(a & outside, b, c, outside, kin[2])
        for label, scope in [("always", common), ("ever", ever)]:
            print("change substitution rule", label, *coverage(a & outside, c, scope))
        print(
            "restrict later nominations to outside kin",
            *coverage(a & outside, c & outside, kin[2]),
        )
        active = set.intersection(*({i for i, j in d[col]} for d in data))
        print("active senders", len(active))
        for scope in (outside, ever):
            first = {(i, j) for i, j in a & scope if i in active}
            print("09 all", len(first), len(first & b & c))


if __name__ == "__main__":
    report(sys.argv[1])

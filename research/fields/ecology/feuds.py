"""Noncommercial research. Aggregate calculations from Jorgensen 1980,
D-PLACE WNAI v3.2, doi:10.5281/zenodo.17602055, CC BY-NC 4.0.
"""

import csv
from collections import Counter, defaultdict
from fractions import Fraction
from hashlib import sha256
from io import StringIO
from itertools import product
from statistics import mean
from subprocess import check_output

BASE = "https://raw.githubusercontent.com/D-PLACE/dplace-dataset-wnai/934e2a499d1b5810aa9a3e4271c22d049e3909c9/cldf/"
NORTH = list(range(1, 35))
CAL = [i for i in range(35, 91) if i != 79]
COAST = NORTH + CAL
ALL = list(range(1, 173))


def read(name, digest):
    b = check_output(["curl", "-fsSL", "--retry", "2", BASE + name + ".csv"]).replace(
        b"\r\n", b"\n"
    )
    assert sha256(b).hexdigest() == digest
    return csv.DictReader(StringIO(b.decode()))


def data():
    d = defaultdict(dict)
    for r in read(
        "data", "701282700c3d57131c6c01a0f3112c7fb76e05b77596d801614ec5b6ac773316"
    ):
        k = int(r["Var_ID"][4:])
        if k not in (135, 269, 270, 271, 343, 352, 360, 361, 362, 364):
            continue
        i = int(r["Soc_ID"][4:])
        v = r["Code_ID"].split("-")[-1]
        assert k not in d[i]
        d[i][k] = None if v == "NA" else int(v)
    for r in read(
        "societies", "d505868abdd837d171aae8e5f454dc2cb4d49b07a654e851fcda317c92a90641"
    ):
        i = int(r["ID"][4:])
        d[i]["language"] = r["Glottocode"] or str(i)
    assert all(len(d[i]) == 11 for i in ALL)
    return d


def values(r):
    # duel, frequent offence, frequent defence, retaliation for poaching,
    # frequent offence without recorded community duels, both, either direction
    def options(k, threshold):
        return [0, 1] if r[k] is None else [int(r[k] >= threshold)]

    return [
        (u, a, b, p, a * (1 - u), a * u, max(a, b))
        for u, a, b, p in product(
            options(352, 2), options(361, 3), options(362, 3), options(360, 3)
        )
    ]


def limits(r, j):
    v = [s[j] for s in values(r)]
    return min(v), max(v)


def tally(d, ids, j):
    pairs = [limits(d[i], j) for i in ids]
    lo = sum(a for a, b in pairs)
    hi = sum(b for a, b in pairs)
    return f"{lo}/{len(ids) - (hi - lo)} [{lo},{hi}]"


def matched(d, ids, x, j, complete=False, strict=False):
    cells = defaultdict(lambda: [[], []])
    for i in ids:
        r = d[i]
        if r[x] is None or r[135] is None or (strict and r[x] == 11):
            continue
        if complete and (r[361] is None or r[352] is None):
            continue
        cells[i <= 34, r[135]][int(r[x] > 1)].append(limits(r, j))
    n = lo = hi = 0
    low = high = 0.0
    for a, b in cells.values():
        m = min(len(a), len(b))
        if not m:
            continue
        n += m
        # All eligible records contribute to the mean over maximum matches.
        for group, sign in ((b, 1), (a, -1)):
            lower = [min(sign * u, sign * v) for u, v in group]
            upper = [max(sign * u, sign * v) for u, v in group]
            low += m * mean(lower)
            high += m * mean(upper)
            lo += sum(sorted(lower)[:m])
            hi += sum(sorted(upper, reverse=True)[:m])
    if not n:
        return "no pairs"
    assert lo - 1e-8 <= low <= high + 1e-8 <= hi + 2e-8
    return f"{n} pairs, mean bounds {100 * low / n:.2f} {100 * high / n:.2f}, count extremes {lo} {hi}"


def contrast(d, ids, k, threshold=3, errors=0):
    # State: number in high raid category, duels in high, duels in low,
    # and number of disagreements with recorded binary classifications.
    states = {(0, 0, 0, 0)}
    for i in ids:
        u = d[i][352]
        a = d[i][k]
        opts = []
        for duel, high in product(range(2), repeat=2):
            cost = int(u is not None and (u > 1) != duel) + int(
                a is not None and (a >= threshold) != high
            )
            if cost <= errors:
                opts.append((high, duel * high, duel * (1 - high), cost))
        states = {
            (n + j, x + y, z + w, c + r)
            for n, x, z, c in states
            for j, y, w, r in opts
            if c + r <= errors
        }
    gaps = [
        (Fraction(x, n) - Fraction(z, len(ids) - n), n, x, z)
        for n, x, z, c in states
        if 0 < n < len(ids)
    ]
    return min(gaps), max(gaps)


def audit(d):
    # Independent exhaustive enumeration of the two missing binary columns.
    def masks(k, t):
        base = sum(1 << j for j, i in enumerate(NORTH) if (d[i][k] or 0) >= t)
        positions = [1 << j for j, i in enumerate(NORTH) if d[i][k] is None]
        return [base + sum(bits) for bits in product(*[(0, p) for p in positions])]

    counts = Counter()
    for u, a in product(masks(352, 2), masks(361, 3)):
        n = a.bit_count()
        x = (u & a).bit_count()
        z = u.bit_count() - x
        counts[n, x, z] += 1
    assert sum(counts.values()) == 2**17
    results = [(Fraction(x, n) - Fraction(z, 34 - n), n, x, z) for n, x, z in counts]
    assert contrast(d, NORTH, 361) == (min(results), max(results))
    for n in (19, 20, 21):
        v = [(x, z, c) for (a, x, z), c in counts.items() if a == n]
        print(
            "frequent",
            n,
            "assignments",
            sum(c for x, z, c in v),
            "nonpositive",
            sum(c for x, z, c in v if x * (34 - n) <= n * z),
            "nonpositive counts",
            sorted((x, z) for x, z, c in v if x * (34 - n) <= n * z),
        )


def run():
    d = data()
    audit(d)
    for a, b in [
        (NORTH, CAL),
        (NORTH + CAL[:5], CAL[5:]),
        (NORTH[:-5], NORTH[-5:] + CAL),
    ]:
        print("regional joint bounds", len(a), tally(d, a, 5), len(b), tally(d, b, 5))
    names = [
        "duel",
        "out",
        "in",
        "poaching",
        "out without duel",
        "out and duel",
        "in or out",
    ]
    for label, ids in (
        ("north", NORTH),
        ("California", CAL),
        ("regional", COAST),
        ("full", ALL),
    ):
        print(label, len(ids), "war absent", sum(d[i][364] == 1 for i in ids))
        for j, name in enumerate(names):
            print(name, tally(d, ids, j))
        joint = [i for i in ids if d[i][352] and d[i][361]]
        print(
            "duel x frequent offence 00 01 10 11",
            *(
                sum((int(d[i][352] > 1), int(d[i][361] == 3)) == x for i in joint)
                for x in product(range(2), repeat=2)
            ),
        )
        absent = [i for i in ids if d[i][364] == 1]
        print("war absent and frequent in or out", tally(d, absent, 6))
        language = defaultdict(list)
        for i in ids:
            language[d[i]["language"]].append(i)
        print("language clusters", len(language))
        for j in (0, 1, 5, 6):
            print(
                names[j],
                "equal cluster weights",
                *(
                    round(
                        100
                        * mean(
                            mean(limits(d[i], j)[s] for i in g)
                            for g in language.values()
                        ),
                        2,
                    )
                    for s in (0, 1)
                ),
            )
    for label, ids in (
        ("north", NORTH),
        ("California", CAL),
        ("regional", COAST),
        ("north plus 35-39", NORTH + CAL[:5]),
        ("north minus 30-34", NORTH[:-5]),
    ):
        for k, t, e in ((361, 3, 0), (361, 3, 1), (361, 2, 0), (362, 3, 0)):
            lo, hi = contrast(d, ids, k, t, e)
            print(
                label,
                k,
                t,
                e,
                *(
                    f"{float(g) * 100:.3f} ({x}/{n} vs {z}/{len(ids) - n})"
                    for g, n, x, z in (lo, hi)
                ),
            )
    for field in ("case", "language"):
        drops = {i if field == "case" else d[i][field] for i in NORTH}
        lower = [
            contrast(
                d,
                [i for i in NORTH if (i if field == "case" else d[i][field]) != x],
                361,
            )[0][0]
            for x in drops
        ]
        print(
            "delete one",
            field,
            len(lower),
            "lowest",
            float(min(lower)),
            "nonpositive",
            sum(v <= 0 for v in lower),
        )
    for own in (False, True):
        ids = [i for i in COAST if d[i][271] and (d[i][271] > 1) == own]
        print(
            "fishing site rights", own, len(ids), *(tally(d, ids, j) for j in range(7))
        )
    for x in (271, 269, 270):
        for j in range(7):
            print(x, names[j], matched(d, COAST, x, j))
    for j in (0, 1, 4, 5):
        print("jointly coded", names[j], matched(d, COAST, 271, j, True))
        print("without mixed", names[j], matched(d, COAST, 271, j, strict=True))
    for code in (1, 2, 3, 4):
        ids = [i for i in COAST if d[i][343] == code]
        print("settlement", code, len(ids), *(tally(d, ids, j) for j in (0, 1, 5)))
    print("north duel codes", sorted(Counter(d[i][352] or 0 for i in NORTH).items()))


if __name__ == "__main__":
    run()

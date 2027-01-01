"""Reconcile place counts and weighted reach using Braund & Associates (2018)."""

from hashlib import sha256
from pathlib import Path
from itertools import combinations
from collections import Counter
from decimal import Decimal
import sys
import pymupdf

PIN = "6ec4f7b95c83dcb0ea3327669ca216ee977ef14f2058abe885fe7f29257ffd86"
WHALING = set(
    "Utqiaġvik,Nuiqsut,Kaktovik,Gambell,Savoonga,Point Hope,Wainwright,Kivalina,Diomede,Wales,Point Lay".split(
        ","
    )
)
NORTH = {"North Slope", "Northwest Arctic", "Seward Peninsula"}


def read(path):
    assert sha256(Path(path).read_bytes()).hexdigest() == PIN

    def clean(s):
        return " ".join((s or "").split())

    def number(s):
        return Decimal(s.strip("%").replace(",", ""))

    with pymupdf.open(path) as doc:

        def rows(page):
            for tab in doc[page - 1].find_tables().tables:
                for values in tab.extract()[1:]:
                    yield list(map(clean, values))

        region = {}
        for group, name in rows(49):
            if group:
                label = group.replace(" (cont.)", "").split(" Seward")[0]
            if name == "Brevig Mission":
                label = "Seward Peninsula"
            if name != "No data":
                region[
                    {"Kodiak City": "Kodiak", "Mentasta Pass": "Mentasta Lake"}.get(
                        name, name
                    )
                ] = label
        R = {}
        for page in [56, 57, 58]:
            for row in rows(page):
                if row[0] == "Total":
                    assert number(row[5]) == 1256
                    continue
                # integer households, tenths of a percentage point, tenths of estimated households
                R[row[0]] = tuple(
                    int(number(row[i]) * factor)
                    for i, factor in [(2, 1), (4, 10), (5, 10)]
                )
        send = [r[0] for page in [59, 60] for r in rows(page)]
    assert len(send) == len(set(send)) == 63 and len(R) == 61
    assert set(region) - WHALING == set(R)
    return R, region, set(send) - WHALING


def mass(R, keys, j=2):
    return sum(R[k][j] for k in keys)


def distribution(R, regions, hit, j):
    # All placements of the same number of matches per region.
    hist = Counter({0: 1})
    for group in sorted(set(regions[k] for k in R)):
        pool = {k for k in R if regions[k] == group}
        freq = Counter(mass(R, s, j) for s in combinations(pool, len(pool & hit)))
        nxt = Counter()
        for x, m in hist.items():
            for y, n in freq.items():
                nxt[x + y] += m * n
        hist = nxt
    return hist


def summary(R, hit):
    return (
        len(R),
        len(hit),
        mass(R, R, 0),
        mass(R, hit, 0),
        mass(R, R),
        mass(R, hit),
        round(mass(R, hit) / mass(R, R), 5),
    )


def main(path):
    R, reg, S = read(path)
    hit = R.keys() & S
    print("sender names after exclusions, union", len(S), len(R.keys() | S))
    print(
        "places, matches, households total/matched, estimated using (tenths) total/matched, matched fraction"
    )
    north = {k for k in R if reg[k] in NORTH}
    for subset in (R.keys(), north, R.keys() - north):
        print(*summary({k: R[k] for k in subset}, hit & subset))
    assert north <= hit
    for omit in ({"Bethel"}, north | {"Bethel"}):
        keep = R.keys() - omit
        print("omit Bethel", len(omit), *summary({k: R[k] for k in keep}, hit & keep))
    print("comparing within regions after excluding Bethel")
    smaller = {k: R[k] for k in R if k != "Bethel"}
    for j in (0, 1, 2):
        hist = distribution(smaller, reg, hit - {"Bethel"}, j)
        target = mass(R, hit - {"Bethel"}, j)
        print(
            j,
            target,
            round(sum(x * n for x, n in hist.items()) / hist.total(), 3),
            sum(n for x, n in hist.items() if x >= target),
            hist.total(),
        )
    print("place matches for alternate Kalskag assignments")
    for k in ["Lower Kalskag", "Upper Kalskag"]:
        print(k, *summary(R, hit | {k}))
    for delta in (-5, 5):
        perturbed = {
            k: (n, p, max(0, w + (delta if k in hit else -delta)))
            for k, (n, p, w) in R.items()
        }
        hist = distribution(perturbed, reg, hit, 2)
        target = mass(perturbed, hit, 2)
        print(
            "matched shift in tenths, share, at least observed",
            delta,
            round(target / mass(perturbed, R), 5),
            sum(n for x, n in hist.items() if x >= target),
        )
    ordered = sorted(hit, key=lambda k: (-R[k][2], k))
    print("remove largest matched places")
    for n in (1, 3, 5, 10):
        keep = R.keys() - set(ordered[:n])
        print(n, *summary({k: R[k] for k in keep}, hit & keep))
    print(
        "same region counts: metric, observed sum, mean, at least observed, placements"
    )
    for merge in (False, True):
        groups = {
            k: (
                "combined"
                if merge and g in ("Western Interior", "Yukon-Kuskokwim Delta")
                else g
            )
            for k, g in reg.items()
        }
        for j in (0, 1, 2):
            hist = distribution(R, groups, hit, j)
            target = mass(R, hit, j)
            print(
                merge,
                j,
                target,
                round(sum(x * n for x, n in hist.items()) / hist.total(), 3),
                sum(n for x, n in hist.items() if x >= target),
                hist.total(),
            )


if __name__ == "__main__":
    main(sys.argv[1])

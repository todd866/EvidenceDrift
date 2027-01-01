"""Recompute Baker et al. distances and change observational scale."""

import hashlib
import sys
from itertools import combinations
from math import comb
from pathlib import Path
from statistics import mean

import openpyxl

HASH = {
    4: "4192e5608a1a6f73a1f08a1b044bd316cff4bdce6e9fc867a90519ecc2f49d68",
    6: "dfb24faf4de65c2d1161d55aa9f5dc6f9ea1ef5c49e85d41dcf8b4f0fa18dbba",
    7: "42f12390e4d3da3d3a5e6555f813f80792c3aca2523a269982e817466843af3e",
}


def book(root, i):
    p = root / f"b76{i}.xlsx"
    if hashlib.sha256(p.read_bytes()).hexdigest() != HASH[i]:
        raise ValueError(p)
    return openpyxl.load_workbook(p, data_only=True, read_only=True)


def matrix(sheet):
    h, *rows = sheet.values
    assert len(set(h[4:])) == len(h) - 4 and all(
        v in (0, 1) for x in rows for v in x[4:]
    )
    a = {x[0]: {key for key, v in zip(h[4:], x[4:]) if v} for x in rows}
    assert len(a) == len(rows) and all(a.values())
    return a


def jac(x, y):
    return len(x & y) / len(x | y)


def check(a, sheet):
    b = list(sheet.values)
    n = len(a)
    assert len(b) == n + 1 and list(b[0][:n]) == list(range(1, n + 1))
    for i, x in enumerate(a.values(), 1):
        assert b[i][0] == i
        for j, y in enumerate(a.values(), 1):
            assert abs(1 - jac(x, y) - float(b[i][j])) < 1e-6
    print(sheet.title, n, comb(n, 2), "pairs matched")


def teeth(a, f, d):
    fox = {i for i, x in a.items() if x & f}
    deer = {i for i, x in a.items() if x & d}
    n = len(a)
    print(
        n,
        "fox",
        len(fox),
        "deer",
        len(deer),
        "both",
        len(fox & deer),
        "uniform P(zero) %.5f" % (comb(n - len(fox), len(deer)) / comb(n, len(deer))),
    )


def compare(a, groups, eligible=lambda i, j: True):
    pairs = [(i, j) for i, j in combinations(a, 2) if eligible(i, j)]
    for same in (True, False):
        vals = [jac(a[i], a[j]) for i, j in pairs if (groups[i] == groups[j]) == same]
        print(
            len(vals),
            sum(v == 0 for v in vals),
            f"{mean(vals):.4f}",
            end=" |" if same else "",
        )
    print()


def main(root):
    m = book(root, 4)
    b = book(root, 7)
    a, s, o = [
        matrix(m[k]) for k in ["Burials_Full", "Burials combined", "Occupation_Full"]
    ]
    for x, n in zip(
        [a, s, o], ["Burials_cult", "Burials_combined_culture", "Occ_cult"]
    ):
        check(x, b[n])
    meta = {x[0]: x for x in list(book(root, 6).active.values)[1:]}
    assert meta.keys() == a.keys()
    site = {i: next(k for k in s if i == k or i.startswith(k + " ")) for i in a}

    def pool(data):
        return {k: set.union(*(data[i] for i in a if site[i] == k)) for k in s}

    for k in s:
        if pool(a)[k] != s[k]:
            print(
                "union discrepancy",
                k,
                sorted(pool(a)[k] - s[k]),
                sorted(s[k] - pool(a)[k]),
            )

    def overlap(i, j):
        return max(meta[i][8], meta[j][8]) <= min(meta[i][7], meta[j][7])

    print("within | between sites: pairs, disjoint, mean similarity")
    compare(a, site)
    compare(a, site, overlap)
    for i, j in combinations(a, 2):
        if site[i] == site[j] and not a[i] & a[j]:
            print("disjoint", i, j)
    f, d = {"Vulpes Canine"}, {"C. elaphus Canine"}
    print(
        "burials, pooled, occupations, occupations including incisors and notched deer"
    )
    teeth(a, f, d)
    teeth(s, f, d)
    teeth(o, {"PfVuCa"}, {"PfCEC"})
    teeth(o, {"PfVuCa", "PfVuIn"}, {"PfCEC", "NtchCEC"})
    k = "Krems-Wachtberg 1B"
    assert "Fox Incisor" in meta[k][10] and f <= a[k]
    r = {**a, k: (a[k] - f) | {"fox incisor"}}
    print("incisor separate: burial and pooled canine counts")
    teeth(r, f, d)
    teeth(pool(r), f, d)
    print(
        "changed distances",
        sum(jac(a[i], a[j]) != jac(r[i], r[j]) for i, j in combinations(a, 2)),
    )
    it = {site[i]: meta[i][6] == "Italy" for i in a}
    for flag in [True, False]:
        sub = [v for i, v in s.items() if it[i] == flag]
        print("Italy", flag, len(sub), "deer", sum(bool(v & d) for v in sub))
    print("both Italy | Italy to outside: pairs, disjoint, mean similarity")
    balzi = {"Barma Grande", "Fanciulli", "Grotta del Caviglione", "Baousso da Torre"}
    u = pool(a)
    out = {i: x for i, x in u.items() if i not in balzi}
    joined = {**out, "Balzi": set.union(*(u[i] for i in balzi))}
    it["Balzi"] = True
    for label, z in [
        ("printed", s),
        ("union", u),
        ("joined", joined),
        ("without complex", out),
    ]:
        print(label)
        teeth(z, f, d)
        for drop in [set(), d | f, d | f | {"T. ner/pel"}]:
            t = {i: v - drop for i, v in z.items() if v - drop}
            print("omit", sorted(drop), "lost", sorted(z.keys() - t.keys()))
            if drop:
                print("same subset before omission")
                compare({i: z[i] for i in t}, it, lambda i, j: it[i] or it[j])
            compare(t, it, lambda i, j: it[i] or it[j])


if __name__ == "__main__":
    main(Path(sys.argv[1]))

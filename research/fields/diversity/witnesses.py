"""Aggregate sensitivity checks on published supplementary tables."""

import hashlib
import itertools as it
import sys
from pathlib import Path

import numpy as np
import openpyxl
from scipy.cluster.hierarchy import linkage, to_tree
from scipy.spatial.distance import cdist

SHA = "7bb9fdd8b63e381103ba7b99c6e643f67a37dc41f51b49d99f9375e64cfcc2ef"


def read(path):
    if hashlib.sha256(Path(path).read_bytes()).hexdigest() != SHA:
        raise ValueError("Unexpected workbook")
    b = openpyxl.load_workbook(path, read_only=True, data_only=True)
    m = {
        a[0].removesuffix(".SG"): a[2] for a in list(b["S26"].values)[2:] if a and a[0]
    }
    x = {(r[0], r[1]): r[3:7] for r in list(b["S4"].values)[2:] if r and r[0]}
    A = {a for a, y in x}
    m.update({"Tanzania_Kisese_LSA": "Tanzania_LSA", "Zambia_LSA": "Zambia_LSA"})
    O = [
        r[2] for r in list(b["S7"].values)[2:] if r and r[0] and r[2].startswith("OAK")
    ]
    Y = ["OAK007"]
    O.remove(Y[0])
    W = ["I9133_noUDG", "I9028"]
    E = ["baa001", "bab001"]
    refs = sorted(
        t
        for t in A
        if m.get(t, "").startswith(
            ("Cameroon", "Malawi", "Kenya", "Tanzania", "Zambia")
        )
    )
    assert len(x) == 2338 and all(x[j, i] == v for (i, j), v in x.items())
    assert set(W + E) == {i for i in A if m.get(i) == "SA_LSA"}
    groups = [
        [a for a in refs if m[a].startswith(c)]
        for c in ("Cameroon", "Kenya", "Malawi", "Tanzania", "Zambia")
    ]
    assert list(map(len, groups)) == [4, 4, 8, 1, 1] and len(set(O + Y + W + E)) == 13
    b.close()
    return x, O, Y, W, E, groups, sorted(i for i in A if m.get(i) == "SA_400BP")


def clade(z, ids):
    _root, nodes = to_tree(linkage(z, method="ward"), rd=True)
    return any(n.count == len(ids) and set(n.pre_order()) == set(ids) for n in nodes)


def score(z):
    # Rows are youngest, west pair, east pair, older eight, later four.
    west, east = z[1:3], z[3:5]
    d = cdist(z[:1], z[1:5])[0]
    return np.array(
        [
            d[:2].min() < d[2:].min(),
            np.linalg.norm(z[0] - west.mean(0)) < np.linalg.norm(z[0] - east.mean(0)),
            clade(z[:13], range(3)),
            clade(z[:13], range(5)),
            clade(z, range(13)),
        ],
        int,
    )


def exact(data):
    x, _, Y, W, E, groups, _ = data
    totals = []
    gains = []
    for group in groups:
        terms = []
        for r in group:
            y, w, v, e, f = [round(x[r, i][0] * 10**6) for i in Y + W + E]
            assert all(
                abs(x[r, i][0] * 10**6 - round(x[r, i][0] * 10**6)) < 1e-5
                for i in Y + W + E
            )
            terms.append((2 * y - e - f) ** 2 - (2 * y - w - v) ** 2)
        totals.append(sum(terms))
        gains.extend(terms)
    return totals, max(gains)


def report(data):
    print("country sums and largest column in units of 1/(4*10^12)", exact(data))
    x, O, Y, W, E, groups, L = data
    refs = list(it.chain.from_iterable(groups))
    core = Y + W + E + O
    assert len(L) == 4

    def vals(a, b):
        return np.array([x[i, j] for i in a for j in b if i != j])

    u = np.array([x[i, j] for i, j in it.combinations(core, 2)])
    v = vals(core, refs)
    print("SNP floor, local n, external n, local min, external max, crossings")
    for n in (0, 1000, 5000, 10000, 50000, 100000):
        a = u[u[:, 3] >= n, 0]
        d = v[v[:, 3] >= n, 0]
        print(
            n,
            len(a),
            len(d),
            f"{a.min():.3f} {d.max():.3f}",
            int(np.sum(a[:, None] <= d)),
        )

    def delta(i):
        return vals([i], W)[:, 0].mean() - vals([i], E)[:, 0].mean()

    y = delta(Y[0])
    print("older positive", sum(bool(delta(i) > 0) for i in O))
    print(f"youngest west minus east {y:.3f}")
    print("SNP floor, older n, older mean, youngest excess, older range")
    for n in (0, 10000, 50000, 100000):
        a = [delta(i) for i in O if vals([i], W + E)[:, 3].min() >= n]
        print(
            n,
            len(a),
            f"{np.mean(a):.3f} {y - np.mean(a):.3f} {min(a):.3f} {max(a):.3f}",
        )
    print("single west/east pairs: youngest excess over older mean")
    for w, e in it.product(W, E):

        def diff(ids, w=w, e=e):
            return vals(ids, [w])[:, 0].mean() - vals(ids, [e])[:, 0].mean()

        print(f"{diff(Y) - diff(O):.3f}")
    r = [delta(i) for i in refs]
    print(f"external west minus east range {min(r):.3f} {max(r):.3f}")
    print("profile, panels, nearest W, centroid W, YWW, YWWEE, core13")

    def profile(panel):
        return vals(core + L, panel)[:, 0].reshape(17, -1)

    def emit(name, panels, center=False):
        out = []
        for panel in panels:
            z = profile(panel)
            out.append(score(z - z.mean(1, keepdims=True) if center else z))
        print(name, len(out), *np.sum(out, axis=0))

    emit("full", [refs])
    emit("omit-country", [[i for i in refs if i not in g] for g in groups])
    emit("balanced", it.product(*groups))
    emit("centered-full", [refs], True)
    emit("centered-balanced", it.product(*groups), True)
    minima = [int(vals(core + L, [i])[:, 3].min()) for i in refs]
    print(
        "smallest pair overlap in each profile column, range", min(minima), max(minima)
    )
    emit("omit-one", [[i for i in refs if i != a] for a in refs])
    for n in [1000, 5000, 10000]:
        panel = [i for i, k in zip(refs, minima) if k >= n]
        emit(f"min{n}-cols{len(panel)}", [panel])
    z = profile(refs)
    print(
        "equal country weight", *score(z / np.sqrt([len(g) for g in groups for i in g]))
    )
    print(
        "country means", *score(np.column_stack([profile(g).mean(1) for g in groups]))
    )
    gain = (z[0] - z[3:5].mean(0)) ** 2 - (z[0] - z[1:3].mean(0)) ** 2
    print(
        "centroid squared distance advantage, strongest column, residual, strongest column minimum overlap for YWWEE"
    )
    print(
        f"{gain.sum():.3f} {gain.max():.3f} {gain.sum() - gain.max():.3f}",
        int(vals(core[:5], [refs[gain.argmax()]])[:, 3].min()),
    )


if __name__ == "__main__":
    report(read(sys.argv[1]))

"""Reproduce the published PCA, check geographical overlap and hold out localities."""

from hashlib import sha256
from pathlib import Path
import sys
import openpyxl
import numpy as np
from itertools import combinations
from collections import Counter


def read(root):
    path = root / "post745.xlsx"
    assert (
        sha256(path.read_bytes()).hexdigest()
        == "f10198a99442aa55256fd5b3a046279ca9e2ac6dfc5690ddc83c5a072b0b5a76"
    )
    book = openpyxl.load_workbook(path, read_only=True, data_only=True)
    a, b = [
        [r for r in book[key].values if any(v is not None for v in r)]
        for key in ["H.MortuaryPCA_a", "I.MortuaryPCA_b"]
    ]
    book.close()
    labels = a[0][1:9]
    a = a[1:]
    assert [r[0] for r in b[-8:]] == list(labels)
    assert [r[0] for r in a] == [r[0] for r in b[1:-8]]
    assert len(a) == len(set(r[0] for r in a)) == 47
    x = np.array([r[1:9] for r in a], float)
    assert np.isin(x, [0, 1]).all() and (x[:, [0, 1, 4, 5]].sum(1) == 1).all()
    scores = np.array([r[1:8] for r in b[1:-8]], float)
    loadings = np.array([r[1:8] for r in b[-8:]], float)
    return (
        np.array([r[0] for r in a]),
        x,
        np.array([r[9] for r in a]),
        np.array([r[10] for r in a]),
        scores,
        loadings,
    )


def pca(x):
    z = (x - x.mean(0)) / x.std(0, ddof=1)
    u, s, v = np.linalg.svd(z, full_matrices=False)
    return u * s, v.T * s / np.sqrt(len(x) - 1), s**2 / s.dot(s)


def site(names):
    multi = [
        "Goyet",
        "Kostenki",
        "Sunghir",
        "Dolní Věstonice",
        "Hohle Fels",
        "Maszycka",
        "Grotta Continenza",
    ]
    return np.array(
        [next((m for m in multi if n.startswith(m + " ")), n) for n in names]
    )


def overlap(cluster, region, loc, y):
    print("cluster region rows localities burial GGO ochre")
    for a, b in sorted(set(zip(cluster.tolist(), region.tolist()))):
        h = (cluster == a) & (region == b)
        print(a, b, int(h.sum()), len(set(loc[h])), *y[h].sum(0).astype(int).tolist())
    for key, other in [(region, cluster), (cluster, region)]:
        pairs = [
            (i, j)
            for i, j in combinations(range(len(y)), 2)
            if loc[i] != loc[j] and key[i] == key[j] and other[i] != other[j]
        ]
        discord = [(i, j) for i, j in pairs if y[i, 0] != y[j, 0]]
        print(
            "cross-locality pairs with same",
            "region" if key is region else "cluster",
            len(pairs),
            "discordant burial",
            len(discord),
            "distinct locality pairs",
            sorted(set(tuple(sorted((str(loc[i]), str(loc[j])))) for i, j in discord)),
        )


def predict(loc, key, y, alpha=0.5):
    # For each target, count each other locality with the label once.
    out = np.empty_like(y, dtype=float)
    available = np.zeros(len(y), bool)
    for i in range(len(y)):
        keep = (loc != loc[i]) & (key == key[i])
        others = np.unique(loc[keep])
        available[i] = bool(len(others))
        votes = [y[keep & (loc == s)].mean(0) for s in others]
        out[i] = (sum(votes) + alpha) / (len(others) + 2 * alpha)
    return out, available


def score(loc, keys, y, alpha):
    fits = [predict(loc, k, y, alpha) for k in keys]
    common = np.logical_and.reduce([k for _, k in fits])
    for sub in [np.ones(len(y), bool), common]:
        print("alpha rows localities", alpha, int(sum(sub)), len(set(loc[sub])))
        for label, (pred, h) in zip(["all", "region", "cluster", "both"], fits):
            loss = (pred - y) ** 2
            avg = np.mean(
                [loss[(loc == s) & sub].mean(0) for s in np.unique(loc[sub])], 0
            )
            print(label, int(sum(h & sub)), avg.round(4))


def losses(s, g, r, y):
    res = []
    for key in [r, g]:
        pred, _ = predict(s, key, y, 0.5)
        loss = (pred - y) ** 2
        res.append(np.mean([loss[s == v].mean(0) for v in np.unique(s)], 0))
    return np.array(res)


def sensitivity(s, g, r, y):
    print("cluster minus region Brier, negative favours cluster")
    for alt in [False, True]:
        z = y.copy()
        if alt:
            z[s == "Reclau Viver GER-8", 0] = 1
        for pooled in [False, True]:
            t = s.copy()
            if pooled:
                t[np.isin(s, ["Mollet III GER-33", "Reclau Viver GER-8"])] = "Serinya"

            def gap(keep):
                a, b = losses(t[keep], g[keep], r[keep], z[keep])
                return b - a

            print("recode, merge, gaps", alt, pooled, gap(t != "").round(5))
            delta = np.array([gap(t != v) for v in np.unique(t)])
            print(
                "single omission min max, wins",
                delta.min(0).round(5),
                delta.max(0).round(5),
                (delta < 0).sum(0),
            )
            if not alt and not pooled:
                print(
                    "cluster fails on burial without",
                    np.unique(t)[delta[:, 0] >= 0].tolist(),
                )
    print("Gravettian clusters")
    for label in ["Věstonice", "Fournol", "Věstonice/Fournol"]:
        h = g == label
        print(
            label,
            sorted(set(r[h].tolist())),
            int(sum(h)),
            len(set(s[h])),
            y[h].sum(0).astype(int),
        )


def plot(s, g, r, y, p, reduced, out):
    import matplotlib.pyplot as plt
    from matplotlib.lines import Line2D

    fig, (ax, b) = plt.subplots(
        1,
        2,
        figsize=(11, 4.6),
        layout="constrained",
        gridspec_kw={"width_ratios": [1.25, 1]},
    )
    groups = [
        "GoyetQ116-1",
        "Kostenki",
        "Věstonice",
        "Věstonice/Fournol",
        "Fournol",
        "GoyetQ2",
        "ElMirón",
        "Villabruna",
    ]
    zones = ["WE", "SWE", "CWE", "CEE", "EE", "SE"]
    colors = ["#be592d", "#006c76"]
    for i, a in enumerate(groups):
        for j, region in enumerate(zones):
            h = (g == a) & (r == region)
            if not h.any():
                continue
            n = int(sum(h))
            k = int(sum(y[h, 0]))
            color = colors[int(k > 0)] if k in (0, n) else "#655188"
            ax.scatter(j, i, s=740, c=color)
            ax.text(
                j,
                i,
                f"{k}/{n}",
                ha="center",
                va="center",
                fontsize=8,
                color="white",
                weight="bold",
            )
    ax.set(
        yticks=range(8),
        yticklabels=groups,
        xticks=range(6),
        xticklabels=zones,
        xlim=(-0.55, 5.55),
        ylim=(7.6, -0.6),
        title="Burials / records by region and genetic cluster",
    )
    ax.grid(color="#efefef")
    ax.set_axisbelow(True)
    for value, label in [(1, "Burial"), (0, "Other deposit")]:
        h = y[:, 0] == value
        xy, count = np.unique(
            np.round(np.c_[p[h, 0], reduced[h]], 5), axis=0, return_counts=True
        )
        b.scatter(*xy.T, s=90 * count, c=colors[value], alpha=0.85, label=label)
    b.axhline(0, color="gray", ls=":")
    b.axvline(0, color="gray", ls=":")
    b.set(
        xlabel="Published first component",
        ylabel="First component without context labels",
        title="After removing the four context labels",
    )
    b.legend(
        handles=[
            Line2D([], [], marker="o", ls="", color=colors[i], label=n)
            for i, n in enumerate(["Other deposit", "Burial"])
        ],
        frameon=False,
        loc="upper left",
    )
    for a in [ax, b]:
        a.spines[["top", "right"]].set_visible(False)
    fig.savefig(out, dpi=130)


def table4(root, p):
    import re, pymupdf

    path = root / "post75.pdf"
    assert (
        sha256(path.read_bytes()).hexdigest()
        == "752240591c282ea4a49d36aab0ce3de4911420647a6493a786f6a7901ec344d1"
    )
    with pymupdf.open(path) as doc:
        s = doc[107].get_text()
        assert "n = 48" in s
        text = (
            s.split("Goyet Q116-1", 1)[1]
            + doc[108].get_text().split("The bivariate projection")[0]
        )
        pairs = np.array(re.findall(r"(-?\d+\.\d+)\s+(-?\d+\.\d+)", text), float)
    print("Table S4 pairs", len(pairs))
    np.testing.assert_allclose(pairs, p[:, [0, 2]], atol=1e-8, rtol=0)


def main(root, out):
    names, x, g, r, p, l = read(root)
    table4(root, p)
    s = site(names)
    y = np.column_stack([x[:, :2].sum(1), x[:, 2:4]])
    fit, loading, var = pca(x)
    sign = np.sign((fit[:, :7] * p).sum(0))
    delta = abs(fit[:, :7] * sign - p).max()
    diff = abs(loading[:, :7] * sign - l).max()
    print(
        "rows, locality bins, patterns, PC1 and PC3 %, worst score and loading differences",
        len(x),
        len(set(s)),
        len(np.unique(x, axis=0)),
        (var[[0, 2]] * 100).round(3),
        "%.3g %.3g" % (delta, diff),
    )
    print("sizes", Counter(s.tolist()).most_common(7))
    print("totals", x.sum(0).astype(int))
    print(
        "burials, PC1 sign matches",
        int(sum(y[:, 0])),
        int(sum((p[:, 0] < 0) == y[:, 0])),
    )
    for jj in [[2, 3, 6, 7], [2, 3]]:
        z, _, v = pca(x[:, jj])
        pc = z[:, 0] * (-1 if z[:, 0] @ y[:, 0] > 0 else 1)
        error = (pc < 0) != y[:, 0]
        print(
            "columns",
            jj,
            "PC1 share",
            round(float(v[0]), 4),
            "sign mismatches",
            int(sum(error)),
            names[error].tolist(),
        )
        if len(jj) == 4:
            reduced = pc
    overlap(g, r, s, y)
    for alpha in [0.1, 0.5, 1.0]:
        score(
            s,
            [np.full(len(x), "all"), r, g, np.char.add(np.char.add(r, "/"), g)],
            y,
            alpha,
        )
    sensitivity(s, g, r, y)
    plot(s, g, r, y, p, reduced, out)
    print("score counts", p.size, l.size)
    np.testing.assert_allclose(fit[:, :7] * sign, p, atol=0.0000051, rtol=0)
    np.testing.assert_allclose(loading[:, :7] * sign, l, atol=0.00000051, rtol=0)


if __name__ == "__main__":
    main(Path(sys.argv[1]), sys.argv[2])

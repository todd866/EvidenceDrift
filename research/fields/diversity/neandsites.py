"""Cross-check Neanderthal segment correlations against two outgroup f3 matrices."""

import hashlib, sys
from pathlib import Path
from itertools import combinations
import numpy as np
import openpyxl


def load(path):
    assert (
        hashlib.sha256(path.read_bytes()).hexdigest()
        == "47e22148602dd77b7bec710fc07c0867c5198cd77a46a5c161703a5919a385b7"
    )
    book = openpyxl.load_workbook(path, read_only=True, data_only=True)

    def table(n):
        (sheet,) = [s for s in book if s.title.startswith(f"table S{n} ")]
        return list(sheet.values)

    labels = table(10)[0][1:]

    def matrix(n):
        rows = table(n)
        assert len(set(rows[0])) == len(rows[0]) == len(rows)
        data = {r[0]: dict(zip(rows[0], r)) for r in rows[1:]}
        assert len(data) == len(rows) - 1
        a = np.array(
            [[float(data[x][y]) if x != y else np.nan for y in labels] for x in labels]
        )
        assert np.allclose(a, a.T, equal_nan=True) and np.isfinite(a).sum() == len(
            labels
        ) * (len(labels) - 1)
        return a

    matrices = [matrix(i) for i in [10, 7, 9]]
    groups = {r[0]: r[2] for r in table(8)[1:] if len(r) > 2 and r[0]}
    pop = {}
    for r in table(1)[1:]:
        if r[9] in labels and r[1] in groups:
            assert pop.setdefault(r[9], groups[r[1]]) == groups[r[1]]
    book.close()
    assert len(pop) == 111 and len(labels) == 169
    early = sorted(x for x in labels if groups.get(x) == "EarlyOoA")
    assert early == [
        "BKBB7240",
        "BKCC7335",
        "BKF6620",
        "OaseNew",
        "UstIshim",
        "ZlatyKunShotgun",
    ]
    assert all(x in pop or x in groups for x in labels)
    return list(labels), matrices, pop, groups, early


def corr(x, y):
    mask = np.isfinite(x + y)
    return np.corrcoef(x[mask], y[mask])[0, 1]


def reversal(m, early, later, east, west):
    delta = m[:, east, None] - m[:, None, west]
    return (delta[early] > 0).all(axis=0) & (delta[later] < 0)


def run(data):
    labels, mats, pop, groups, names = data
    z, f, h = mats
    I = list(range(len(labels)))
    E = [labels.index(n) for n in names]
    B = labels.index("BK1653")
    P = [i for i in I if labels[i] in pop]
    A = [i for i in I if i not in P + E]
    X = [i for i in P if pop[labels[i]] == "EAS"]
    Y = [i for i in P if pop[labels[i]] == "WEur"]
    U = [i for i in I if i not in E + [B]]
    print("all pairs, segment vs 1240k", round(corr(z, f), 6))
    print(
        "early rows, mean segment correlation and correlation with 1240k",
        round(np.nanmean(z[E]), 6),
        round(corr(z[E], f[E]), 6),
    )
    for ix in [E[:3], E[3:]]:
        pairs = list(combinations(ix, 2))
        print(
            "BK" if ix == E[:3] else "other early",
            len(pairs),
            np.round([z[i, j] for i, j in pairs], 5),
        )
    pairs = [(i, j) for i, j in combinations(E, 2) if j not in E[:3]]
    print(
        "cross-site pairs",
        len(pairs),
        "mean, max",
        np.round(
            [np.mean([z[i, j] for i, j in pairs]), max(z[i, j] for i, j in pairs)], 5
        ),
    )
    print(
        "sample mean_segment corr1240 corrAA (162 external) | EAS-WEur | Tianyuan-Kostenki"
    )
    for i in E + [B]:
        print(
            labels[i],
            *(
                f"{v:.6f}"
                for v in [
                    z[i, U].mean(),
                    corr(z[i, U], f[i, U]),
                    corr(z[i, U], h[i, U]),
                    *[m[i, X].mean() - m[i, Y].mean() for m in mats],
                    *[
                        m[i, labels.index("Tianyuan")]
                        - m[i, labels.index("Kostenki14Shotgun")]
                        for m in mats
                    ],
                ]
            ),
        )
    print("east west comparisons", len(X), len(Y))
    flags = [reversal(m, E[:3], B, X, Y) for m in mats]
    allpass = np.logical_and.reduce(flags)
    print(
        "reversed segment, 1240k, archaic array, all",
        *[a.sum() for a in flags + [allpass]],
    )
    for axis in (0, 1):
        frac = (allpass.sum() - allpass.sum(axis=axis)) / (
            allpass.size - allpass.shape[axis]
        )
        print("delete one", axis, round(frac.min(), 5), round(frac.max(), 5))
    print("substitute for later person, same preLGM cluster")
    for j in A:
        if groups[labels[j]] == groups[labels[B]]:
            print(
                labels[j],
                np.logical_and.reduce(
                    [reversal(m, E[:3], j, X, Y) for m in mats]
                ).sum(),
            )
    for panel in [P, X, Y, [j for j in P if j not in X + Y], [j for j in A if j != B]]:
        for m in (f, h):

            def contrast(i, j):
                return corr(z[i, panel] - z[j, panel], m[i, panel] - m[j, panel])

            values = [contrast(i, B) for i in E[:3]]
            print(
                "panel",
                len(panel),
                "1240k" if m is f else "archaic",
                np.round(values, 4),
            )
            if panel == P:
                comp = [np.mean([contrast(i, j) for i in E[:3]]) for j in A]
                print(
                    "later mean, substitute median, rank of later among",
                    len(A),
                    round(np.mean(values), 5),
                    round(np.median(comp), 5),
                    sum(v >= np.mean(values) for v in comp),
                )


def draw(data, dest):
    import matplotlib.pyplot as plt

    labels, mats, pop, groups, names = data
    z, f, h = mats
    B = labels.index("BK1653")
    X = [i for i, n in enumerate(labels) if pop.get(n) == "EAS"]
    Y = [i for i, n in enumerate(labels) if pop.get(n) == "WEur"]
    fig, axes = plt.subplots(1, 3, figsize=(10, 4.7), sharey=True, layout="constrained")
    fig.suptitle("Bacho Kiro changes direction across all three measures", fontsize=15)
    for ax, m, title, scale in zip(
        axes,
        mats,
        ["Segment correlation", "1240k allele sharing", "Archaic array sharing"],
        [1, 1000, 1000],
    ):
        ids = [labels.index(n) for n in names] + [B]
        ax.axvspan(-1, 0, color="#f3eee6")
        ax.axvline(0, color="#696969", lw=0.8)
        ax.axhline(2.5, color="#b5b5b5", ls=":")
        ax.axhline(5.5, color="#b5b5b5", ls=":")
        values = [scale * (m[i, X].mean() - m[i, Y].mean()) for i in ids]
        for j, v in enumerate(values):
            color = "#0c7169" if j < 3 else "#a04013" if j == 6 else "#55585c"
            ax.plot([0, v], [j, j], lw=2, c=color)
            ax.scatter(v, j, s=42, color=color, zorder=3)
        lim = max(abs(v) for v in values) * 1.17
        ax.set_xlim(-lim, lim)
        ax.set_title(title, fontsize=11)
        ax.set_xlabel("EAS − WEur" + ("  (× 1,000)" if scale > 1 else ""))
        ax.spines[["left", "top", "right"]].set_visible(False)
        ax.tick_params(axis="y", length=0)
    axes[0].set_yticks(
        range(7),
        [
            "Bacho Kiro BB7",
            "Bacho Kiro CC7",
            "Bacho Kiro F6",
            "Oase",
            "Ust’-Ishim",
            "Zlatý kůň",
            "Bacho Kiro 1653",
        ],
    )
    axes[0].invert_yaxis()
    fig.supxlabel(
        "Left favours the 36 western comparison groups. Right favours the 37 eastern groups.",
        fontsize=10,
    )
    fig.savefig(dest, dpi=135)


if __name__ == "__main__":
    data = load(Path(sys.argv[1]))
    run(data)
    draw(data, sys.argv[2])

"""Reconcile Alathar body estimates with footprint lengths and skeletal comparators."""

import re
import sys
from collections import defaultdict
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pymupdf
from scipy.optimize import linprog
from scipy.spatial import ConvexHull

from contactreach import sediment


def get(root):
    sediment(root)
    with pymupdf.open(root / "aba8940_SM.pdf") as doc:

        def words(n):
            return " ".join(doc[n - 1].get_text().split())

        t = words(37)
        assert "73.29 + 3.78*FPL ± 5.4" in t and "3.94 + 1.87*FPL ± 3.70" in t
        s = words(40).split("Table S11.")[1]
        a = re.findall(r"((?:HPR|PR)\d+) [RL] ([\d.-]+) ([\d.-]+)", s)
        b = re.findall(
            r"((?:HPR|PR)\d+) ([\d.-]+) ([\d.-]+)", words(41).split("Table S13.")[1]
        )
        assert len(a) == len(b) == 7 and [r[0] for r in a] == [r[0] for r in b]
        ids = [r[0] for r in a if r[1] != "-"]
        assert ids == [r[0] for r in b if r[1] != "-"]

        def numeric(rows):
            return np.array([r[1:] for r in rows if r[0] in ids], float)

        def data(first):
            m = defaultdict(list)
            for i in range(first, first + 3):
                lines = [
                    s.strip() for s in doc[i - 1].get_text().splitlines() if s.strip()
                ]
                for j, taxon in enumerate(lines):
                    if taxon in ["H. sapiens", "H. neanderthalensis"]:
                        m[(taxon, lines[j - 1].rstrip("*"))].append(float(lines[j + 2]))
            return m

        h, w = data(42), data(45)
        assert sum(map(len, h.values())) == 116 and sum(map(len, w.values())) == 91
    pairs = {k: (h[k][0], w[k][0]) for k in h if len(h[k]) == len(w[k]) == 1}
    return ids, numeric(a), numeric(b), pairs


def infer(length):
    return [73.29, 3.94] + np.array([3.78, 1.87]) * length[:, None]


def gap(p, ref):
    # Smallest multiplier of the two printed error scales allowing a convex combination.
    n = len(ref)
    sol = linprog(
        np.r_[np.zeros(n), 1],
        A_ub=np.c_[np.vstack([ref.T, -ref.T]), [-5.4, -3.7] * 2],
        b_ub=np.r_[p, -p],
        A_eq=[np.r_[np.ones(n), 0]],
        b_eq=[1],
        method="highs",
    )
    assert sol.success
    return sol.fun


def main(root, out):
    ids, length, tab, pairs = get(root)
    pred = infer(length[:, 0])
    print("track hallux D2 printed height mass predicted height mass residuals")
    for name, l, t, p in zip(ids, length, tab, pred):
        print(name, *l, *t, *np.round(p, 4), *np.round(t - p, 4))
    print(
        "printed mass range and mean",
        tab[:, 1].min(),
        tab[:, 1].max(),
        tab[:, 1].mean(),
    )
    print(
        "table means and dropping HPR003",
        tab.mean(0),
        np.delete(tab, 2, axis=0).mean(0),
    )
    print(
        "both labels",
        [(k, v) for k, v in pairs.items() if k[1] in ["Mladec 30", "Mladeč 30"]],
    )
    fig, axes = plt.subplots(1, 2, figsize=(10, 4.7))
    ax = axes[0]
    for i, (l, m) in enumerate(zip(length[:, 0], tab[:, 1])):
        ax.plot([l, l], [m, pred[i, 1]], color="#999999", lw=1)
        ax.annotate(
            ids[i],
            (l, m),
            xytext=[(16, -14), (-12, 10), (-13, 10), (-14, 10), (0, -14), (0, 7)][i],
            textcoords="offset points",
            ha="center",
            size=8,
        )
    ax.scatter(length[:, 0], tab[:, 1], color="#a63817", label="Table S13")
    ax.plot(
        [23, 30], infer(np.array([23, 30]))[:, 1], color="#125f79", label="Equation 3"
    )
    ax.set(
        xlabel="Heel to big toe (cm)",
        ylabel="Estimated mass (kg)",
        title="Which masses follow the equation?",
        ylim=(47, 61),
    )
    ax.legend(loc="lower right", frameon=False)
    ax = axes[1]
    for taxon, col, label in [
        ("H. sapiens", "#0b796d", "Sapiens"),
        ("H. neanderthalensis", "#79599a", "Neanderthal"),
    ]:
        for omit in [False, True]:
            ref = np.array(
                [
                    v
                    for (k, name), v in pairs.items()
                    if k == taxon
                    and (not omit or name not in ["Mladec 30", "Mladeč 30"])
                ]
            )
            hull = ConvexHull(ref)
            print(
                taxon, len(ref), "omit ambiguous", omit, "area", round(hull.volume, 2)
            )
            for tag, vals in [
                ("table", tab),
                ("hallux", pred),
                ("D2", infer(length[:, 1])),
            ]:
                gs = np.array([gap(p, ref) for p in vals])
                print(tag, "inside", sum(gs < 1e-8), "gap", *np.round(gs, 3))
            if omit:
                band = ref[
                    (ref[:, 0] >= pred[:, 0].min()) & (ref[:, 0] <= pred[:, 0].max())
                ]
                residual = band[:, 1] - (3.94 + 1.87 * (band[:, 0] - 73.29) / 3.78)
                print(
                    "within stature range n positive median mass residual",
                    len(band),
                    sum(residual > 0),
                    round(np.median(residual), 2),
                )
                print(
                    "min vertical fossil offset from line",
                    round(
                        np.min(ref[:, 1] - (3.94 + 1.87 * (ref[:, 0] - 73.29) / 3.78)),
                        3,
                    ),
                )
                ax.scatter(*ref.T, color=col, s=9)
                ax.fill(*ref[hull.vertices].T, color=col, alpha=0.16, label=label)
    ax.plot(*infer(np.array([23.9, 28.8])).T, color="#125f79", label="Equations 2–3")
    ax.scatter(*tab.T, color="#a63817", s=20, label="Table S13")
    ax.set(
        xlabel="Estimated stature (cm)",
        ylabel="Estimated mass (kg)",
        title="One length predicts both quantities",
    )
    ax.legend(frameon=False, fontsize=8, ncol=2, loc="upper left")
    ax.set_ylim(42, 99)
    for p in axes:
        p.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    fig.savefig(out, dpi=130)


if __name__ == "__main__":
    main(Path(sys.argv[1]), sys.argv[2])

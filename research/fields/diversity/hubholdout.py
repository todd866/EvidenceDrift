"""Transfer spatial gradients across age bands using only within-band contrasts."""

from pathlib import Path
import sys
import numpy as np
import openpyxl
from scipy.optimize import nnls
from oahub import read, travel, arc


def center(x, b):
    out = x.copy().astype(float)
    for i in np.unique(b):
        out[b == i] -= x[b == i].mean(0)
    return out


def load(root, penalty=5):
    data, _, grid = read(root)
    book = openpyxl.load_workbook(root / "hub.xlsx", read_only=True, data_only=True)

    def table(n):
        return list(book["Supplementary Data " + str(n)].values)[3:]

    kpos = next(r[2:4] for r in table(2) if r[4] == "Kostenki14")
    raw = {r[0]: r[1:] for r in table(3)}
    names = np.array([r[0] for r in table(11)])
    book.close()
    keep = (data[:, 4] > 0.75) & (data[:, 0] > 0)
    age, lat, lon, kb, w = data[keep].T
    geo = np.column_stack([lat, lon])
    names = names[keep]
    k, t, u = np.array([raw[n] for n in names]).T
    # Extend candidate latitude locally to compute routes to the reference.
    pos = np.array([[28.75, 52.75], [26.25, 56.25], [33, 36], kpos])
    c, x, raw = travel(geo, grid, -80, penalty, extra=pos[-1:])
    closest = arc(pos, c).argmin(1)
    d = x[closest].T / 1000
    d[:, -1] *= -1
    y = np.column_stack([kb, k, t, u, k - t, k - u, kb - k])
    return age, geo, y, d, names, c[closest]


def transfer(y, d, b):
    # Already centred, with a separate intercept eliminated in each period.
    out = np.zeros((len(y), 8))
    for j in np.unique(b):
        train = b != j
        for i, cols in enumerate([[0], [1], [2], [3], [0, 3], [1, 3], [2, 3]], 1):
            a = d[:, cols]
            out[~train, i] = a[~train] @ nnls(a[train], y[train])[0]
    return out


def rmse(y, p):
    return np.mean((y[:, None] - p) ** 2, axis=0) ** 0.5


def inspect_panel(age, y, d, cuts, verbose):
    b = np.digitize(age, cuts)
    x = center(d, b)
    z = center(y, b)
    p = transfer(z[:, 0], x, b)
    print("cuts", cuts, "pooled RMSE x10000", np.round(rmse(z[:, 0], p) * 10000, 2))
    if verbose:
        for i in np.unique(b):
            h = b == i
            print(
                "band",
                i,
                h.sum(),
                "RMSE x10000",
                np.round(rmse(z[h, 0], p[h]) * 10000, 2),
            )
            print(
                "corr KB",
                np.round(np.corrcoef(np.column_stack([x[h], z[h, 0]]).T)[-1, :4], 3),
            )
            print(
                "slopes x10000",
                np.round(x[h].T @ z[h, 0] / (x[h] ** 2).sum(0) * 10000, 2),
            )
        for label, a, v in [("all", d, y), ("within", x, z)]:
            print(
                label,
                "correlations rows upland Hormuz Levant proximity; columns KB K T U K-T K-U KB-K",
            )
            print(np.round(np.corrcoef(np.column_stack([a, v]).T)[:4, 4:], 3))
            for j in [0, 3]:
                q = a[:, j] - a[:, j].mean()
                print(
                    "slope components U, K-U, KB-K, total x10000",
                    np.round(q @ v[:, [3, 5, 6, 0]] / (q @ q) * 10000, 3),
                )
        print("within predictor correlations", np.round(np.corrcoef(x.T), 3))
    return p


def tail(age, y, d, n):
    from itertools import permutations

    old = age > 20000
    for exclude in [None, *sorted(n[old])]:
        keep = n != exclude
        b = np.digitize(age[keep], [5001, 10001, 20001])
        x = center(d[keep], b)
        z = center(y[keep], b)
        m = b == 3
        p = transfer(z[:, 0], x, b)
        a = x[m]
        v = z[m, 0]
        r = np.corrcoef(np.column_stack([a, v]).T)[-1, :4]
        u = a / np.linalg.norm(a, axis=0)
        deltas = np.array(list(permutations(v))) @ (u[:, 3] - u[:, 0])
        print(
            "omit",
            exclude,
            "old r",
            r.round(3),
            "RMSE x10000",
            np.round(rmse(v, p[m, :5]) * 10000, 2),
            "K proximity minus upland r upper count",
            int((deltas >= deltas[0] - 1e-12).sum()),
            len(deltas),
        )
        if exclude is None:
            for label, values, row in zip(n[old], y[old], a):
                print(
                    label,
                    "KB",
                    round(float(values[0]), 6),
                    "centred distances",
                    row.round(3),
                )
            print(
                "old raw and contrasts",
                np.round(np.corrcoef(np.column_stack([a, z[m]]).T)[:4, 4:], 3),
            )
            print("old predictor correlations", np.corrcoef(a.T).round(3))


def sensitivity(root, age, d, n):
    from hubproxy import WEST, proxy, solve

    book = openpyxl.load_workbook(root / "hub.xlsx", read_only=True, data_only=True)

    def table(j):
        return list(book["Supplementary Data " + str(j)].values)[3:]

    das = {r[0]: np.array(r[1:3]) for r in table(3)}
    stat = {r[2]: r[5] for r in table(10)}
    vals = {r[0]: r[1:] for r in table(11)}
    book.close()
    basal, k, e, w = np.array([vals[i] for i in n]).T
    p = proxy(np.array([stat.get(i, 0.0) for i in n]), 3)
    east = das["Onge"] + p[:, None] * (das["Han"] - das["Onge"])
    obs = np.array([das[i] for i in n])
    for drop in [None, *WEST]:
        target = np.mean([das[r][1] for r in WEST if r != drop])
        wr, kr = solve(obs, basal, das["Gumuz"], target, east)
        if drop is None:
            np.testing.assert_allclose(kr, k, rtol=0, atol=1e-10)
            np.testing.assert_allclose(wr, w, rtol=0, atol=1e-10)
        old = age > 20000
        print(
            "calibration omitted",
            drop,
            "old min WEC",
            round(float(wr[old].min()), 5),
            "still above",
            int(sum(wr[old] > 0.75)),
            "fixed old correlations",
            np.corrcoef(np.column_stack([d[old], kr[old]]).T)[-1, :4].round(3),
        )


def plot(age, y, d, n, out):
    import matplotlib.pyplot as plt

    fig, (a, b) = plt.subplots(1, 2, figsize=(10, 4.4))
    groups = np.digitize(age, [5001, 10001, 20001])
    for j, (color, lab) in enumerate(
        zip(
            ["#748f9a", "#246f67", "#b47315", "#a63929"],
            ["3–5", "5–10", "10–20", "20–36"],
        )
    ):
        h = groups == j
        a.scatter(d[h, 0], y[h, 0], c=color, label=lab + " ka", s=30)
        xx = d[h, 0]
        a.plot(
            [xx.min(), xx.max()],
            np.polyval(np.polyfit(xx, y[h, 0], 1), [xx.min(), xx.max()]),
            color=color,
        )
    a.set(
        xlabel="Upland route cost (thousand km equivalent)",
        ylabel="Corrected allele sharing (KB)",
        title="The slope changes in the oldest band",
    )
    a.legend(frameon=False, fontsize=9)
    h = groups == 3
    for name, x, v in zip(n[h], -d[h, 3], y[h, 0]):
        b.scatter(x, v, color="#a63929", s=35)
        dx, dy = {
            "Krems": (5, 2),
            "Vestonice16": (-5, -12),
            "GoyetQ116-1": (-5, 6),
            "Sunghir": (6, -3),
            "Bacho_Kiro_UP": (5, 4),
            "Muierii": (-5, 7),
        }[name]
        b.annotate(
            name.replace("_", " "),
            (x, v),
            xytext=(dx, dy),
            textcoords="offset points",
            ha="left" if dx > 0 else "right",
            fontsize=8,
        )
    b.set(
        xlabel="Kostenki route cost (thousand km equivalent)",
        title="Six European groups, 29.8–35.2 ka",
        ylim=(0.551, 0.575),
    )
    for ax in [a, b]:
        ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    fig.savefig(out, dpi=145)


def main(root):
    for cost in [5, 1]:
        age, g, y, d, n, c = load(root, cost)
        print("water cost", cost, "points", c)
        if cost == 5:
            plot(age, y, d, n, sys.argv[2])
            sensitivity(root, age, d, n)
        tail(age, y, d, n)
        for cuts in [
            [5001, 10001, 20001],
            [5001, 10001],
            [4001, 6001, 10001, 20001],
            [5001, 8001, 12001, 20001],
        ]:
            inspect_panel(age, y, d, cuts, cost == 5 and len(cuts) == 3)


if __name__ == "__main__":
    main(Path(sys.argv[1]))

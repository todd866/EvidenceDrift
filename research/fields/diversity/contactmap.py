"""Cross-study placement of a hypothetical additional human ancestry pulse."""

import hashlib
import re
import sys
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import openpyxl
import pymupdf
from scipy.optimize import minimize

from neandreturn import read as li

D, C, V = "Neandertal D5", "Chagyrskaya 8", "Vindija 33.19"
AGES = {D: 120, C: 60, V: 45, "Denisova 3": 60}
MASS = "pnas.2534576123.sapp.pdf"


def read(root):
    for n, h in [
        (
            "gn81.xlsx",
            "dbadc25cdf253dd51015efa6283dbc32a90e0e6e5709f5087e07cff9faf03f9e",
        ),
        (MASS, "df745d721cd559d043a9ce1aca8576ee072b7078fe5e9deb46d46b1d015d0640"),
    ]:
        if hashlib.sha256((root / n).read_bytes()).hexdigest() != h:
            raise ValueError(n)
    wb = openpyxl.load_workbook(root / "gn81.xlsx", data_only=True, read_only=True)
    data = {}
    for row in list(wb.active.values)[3:]:
        if not any(row):
            continue
        name, b, _, _, n, *x = [v for v in row if v is not None]
        assert np.all(np.subtract(x[3:], x[:3]) == AGES[b])
        assert x[4] <= x[3] <= x[5]
        data.setdefault(name, {})[b] = (n, *x[3:])
    wb.close()
    assert len(data) == 14 and all(set(t) == set(AGES) for t in data.values())
    models = {}
    with pymupdf.open(root / MASS) as doc:
        for i in [62, 63]:
            s = " ".join(doc[i - 1].get_text().split())

            def vals(key, text=s):
                m = re.search(r"\b" + key + r"\s+([\d.]+)\s+([\d.]+)\s+([\d.]+)", text)
                return np.array(m.groups(), float) / 1000

            models[i] = (
                vals(r"t_Chag8_Vin(?:33.19)?"),
                vals("t_N"),
                [vals(key)[0] for key in ["t_Chag8", "t_D5", r"t_Vin(?:33.19)?"]],
            )
    pairs = set.intersection(*(set(x) for x in li(root)[-1]))
    return data, models, pairs


def window(row, shifts=None):
    # Each input after the count has a centre, low and high.
    delta = shifts or {}
    x = {b: np.array(row[b][1:]) + delta.get(b, 0) for b in (C, V, D)}
    return np.array(
        [[max(x[C][i], x[V][i]), x[D][j]] for i, j in [(0, 0), (2, 1), (1, 2)]]
    )


def intersect(x):
    return np.array([np.max(x[..., 0], axis=0), np.min(x[..., 1], axis=0)]).T


def inside(w, t):
    return (w[..., 0] < t) & (t < w[..., 1])


def unit(lat, lon):
    a, b = np.radians([lat, lon])
    return np.array([np.cos(a) * np.cos(b), np.cos(a) * np.sin(b), np.sin(a)])


def displacement(origin, t, split, c, v):
    # Kilometres per generation. Legs from contact to split, split to C and V.
    ends = np.array([unit(*origin), unit(51.44, 83.15), unit(46.30, 16.08)])
    durations = np.array([t - split, split - c, split - v]) / 0.025
    if durations.min() <= 0:
        raise ValueError("nonpositive branch duration")

    def dist(p):
        return 6371 * np.arccos(np.clip(ends @ p, -1, 1))

    lower = max(
        dist(p)[j] / (durations[i] + durations[j])
        for i, p in enumerate(ends)
        for j in range(i)
    )

    def rates(x):
        return dist(unit(*x[:2])) / durations

    candidates = []
    for a, b in [(50, 50), (40, 45), (55, 60)]:
        opt = minimize(
            lambda x: x[2],
            [a, b, 6.0],
            method="SLSQP",
            bounds=[(-90, 90), (-180, 180), (0, None)],
            constraints={"type": "ineq", "fun": lambda x: x[2] - rates(x)},
            options={"ftol": 1e-11, "maxiter": 300},
        )
        candidates.append((max(rates(opt.x)), *opt.x[:2]))
    return lower, *min(candidates)


def saturation(p, split, c, v):
    # At the C-V pair bound B must divide the shorter arc in the time ratio.
    a, b = unit(51.44, 83.15), unit(46.30, 16.08)
    arc = np.arccos(a @ b)
    total = 2 * split - c - v
    part = arc * (split - c) / total
    mid = (a * np.sin(arc - part) + b * np.sin(part)) / np.sin(arc)
    return split + total * np.arccos(mid @ unit(*p)) / arc


def geography(models):
    print(
        "S | ka | origin | lower and feasible km/25 years | feasible split lat lon | saturation ka"
    )
    for i, (l, r, (c, _, v)) in models.items():
        for t in (90, 100, 110, 117, 120):
            if not l[0] < t < r[0]:
                continue
            for name, p in [
                ("Carmel", (32.67, 34.97)),
                ("Zagros", (33, 48)),
                ("Gulf", (27, 51)),
                ("Caucasus", (43, 43)),
                ("CentralAsia", (40, 68)),
            ]:
                print(
                    i - 38,
                    t,
                    name,
                    *np.round(displacement(p, t, l[0], c, v), 4),
                    round(saturation(p, l[0], c, v), 3),
                )


def main(root, out):
    data, models, pairs = read(root)
    dates = sorted({t for t, _ in pairs})
    print("shared Li settings", sorted(pairs))
    print("56 reference comparisons, 168 age offsets verified")
    names = sorted(
        data, key=lambda a: min(data[a][b][0] for b in (C, V, D)), reverse=True
    )
    minima = np.array([min(data[a][b][0] for b in (C, V, D)) for a in names])
    print("minimum SNPs | point endpoints | inner | outer | sample")
    x = np.array([window(data[a]) for a in names])
    for n, w, a in zip(minima, x, names):
        print(n, *w.ravel(), a)
    for cutoff in [0, 300, 1000, 5000, 10000]:
        z = x[minima >= cutoff]
        print(
            "minimum",
            cutoff,
            len(z),
            "intersection point inner outer",
            *intersect(z).ravel(),
        )
        for t in dates:
            print(t, *inside(z, t).sum(axis=0))
    core = minima >= 1000
    g = intersect(x[core])
    print("alternate reference ages, all retained rows")
    for name, ages in [("published", [60, 120, 45]), ("Li", [80, 122, 52])] + [
        (str(k), v[2]) for k, v in models.items()
    ]:
        delta = {b: t - AGES[b] for b, t in zip((C, D, V), ages)}
        w = intersect(
            np.array(
                [window(data[a], delta) for a, n in zip(names, minima) if n >= 1000]
            )
        )
        print(
            name,
            "C D V",
            *np.round(ages, 2),
            "point inner outer",
            *np.round(w.ravel(), 2),
        )
    print("joint model, split means and endpoint stress")
    bars = []
    for i, (l, r, _) in models.items():
        v = np.array([[l[0], r[0]], [l[2], r[1]], [l[1], r[2]]])
        print(i, *np.round(v.ravel(), 3), "margin at 120", round(r[0] - 120, 3))
        bars.append(v)
    print("common numerical screen", np.round(intersect(np.array([g, *bars])), 3))
    geography(models)
    fig, ax = plt.subplots(figsize=(8, 5.3))
    shown = [(a, v) for a, v, n in zip(names, x, minima) if n >= 300] + [
        ("Joint fit S24", bars[0]),
        ("Joint fit S25", bars[1]),
    ]
    for j, (_, w) in enumerate(shown):
        for (l, r), c, width in zip(
            w[[2, 0, 1]], ["#d7e3e1", "#729c9a", "#153f4d"], [3, 7, 3]
        ):
            if l < r:
                ax.hlines(j, l, r, color=c, lw=width)
    for t in dates:
        ax.axvline(t, ls="--", color="#b75a36", lw=1.3)
    ax.set(
        yticks=np.arange(len(shown)),
        yticklabels=[a for a, _ in shown],
        xlabel="Thousands of years before present",
        xlim=(60, 215),
        ylim=(len(shown) - 0.4, -0.7),
    )
    ax.set_title(
        "When could one contribution reach both later lineages?",
        loc="left",
        pad=10,
        weight="bold",
        size=12,
    )
    ax.spines[["top", "right", "left"]].set_visible(False)
    ax.tick_params(axis="y", length=0)
    fig.tight_layout()
    fig.savefig(out, dpi=150)


if __name__ == "__main__":
    main(Path(sys.argv[1]), sys.argv[2])

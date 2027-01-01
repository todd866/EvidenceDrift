"""Possible age separations in subtidal collections summarised by Albano et al."""

from pathlib import Path
import hashlib, sys, zipfile, xml.etree.ElementTree as ET
import numpy as np
from scipy.optimize import milp, Bounds, LinearConstraint
from scipy.stats import spearmanr
from itertools import permutations


def load(root):
    for name, d in [
        ("alb.txt", "e8e188b02952926b2100aa7914aa1a2aa0057522ba6a578022c0c921f2c2f833"),
        (
            "alb.docx",
            "79b3750d3efd16a9fdf8dd093bf777a1eb49ac261f8e7a808223f632a589ff03",
        ),
    ]:
        assert hashlib.sha256((root / name).read_bytes()).hexdigest() == d
    with zipfile.ZipFile(root / "alb.docx") as z:
        doc = ET.fromstring(z.read("word/document.xml"))
    tabs = doc.findall(".//{*}tbl")

    def table(i):
        return [
            ["".join(c.itertext()) for c in r.findall("{*}tc")]
            for r in tabs[i].findall("{*}tr")
        ]

    counts = {r[0]: int(r[2]) for r in table(2)[1:]}
    assert sum(counts.values()) == 149
    text = (root / "alb.txt").read_text().splitlines()
    out = []
    for group, ids in [
        ("shallow soft", ["SG10", "SG20", "SG30", "SG40", "NG10", "NG30"]),
        ("shallow hard", ["S12-S58", "S16-S59", "S14-S52", "S13-S53"]),
    ]:
        (j,) = [i for i, line in enumerate(text) if line.startswith(group + " (")]
        for k, name in enumerate(ids, 1):
            title, m, bounds, r = [s.split("\t")[k] for s in text[j : j + 4]]
            a, b = map(int, bounds.split("–"))
            depths = [int(row[4]) for row in table(0) if row[0] in name.split("-")]
            assert len(depths) == 2
            out.append((title, counts[name], a, int(m), b, float(r), depths))
    return out


def quant(n, q):
    u = q * (n - 1)
    return np.maximum(0, 1 - np.abs(np.arange(n) - u))


def extrema(n, a, m, b, gap, tail, epsilon=0.001):
    # Ordered continuous ages. Each indicator encodes one qualifying pair.
    i, j = np.triu_indices(n, 1)
    d = np.eye(n)[j] - np.eye(n)[i]
    cap = (b + 0.5) / (1 - tail * (n - 1))
    big = cap + gap + 1
    k = len(i)
    order = np.diff(np.eye(n), axis=0)
    q = np.array([quant(n, p) for p in (tail, 0.5, 1 - tail)])
    center = np.array([a, m, b])
    mat = np.vstack(
        [
            np.pad(np.vstack([order, q]), ((0, 0), (0, k))),
            np.column_stack([d, -big * np.eye(k)]),
        ]
    )
    low = np.r_[np.zeros(n - 1), center - 0.5, np.full(k, gap - big)]
    high = np.r_[np.full(n - 1, np.inf), center + 0.5, np.full(k, gap - epsilon)]
    cost = np.r_[np.zeros(n), np.ones(k)]
    ans = []
    for sign in [1, -1]:
        res = milp(
            sign * cost,
            integrality=cost,
            bounds=Bounds(0, np.r_[np.full(n, cap), np.ones(k)]),
            constraints=LinearConstraint(mat, low, high),
            options={"mip_rel_gap": 0},
        )
        assert res.success and res.mip_gap < 1e-6
        x = res.x[:n]
        assert min(np.diff(x)) >= -1e-5 and max(abs(q @ x - center)) <= 0.50001
        total = round(sign * res.fun)
        if epsilon:
            assert np.count_nonzero(d @ x >= gap - 0.0005) == total
        ans.append(total)
    return ans


def main(root):
    rows = load(root)
    result = []
    print(
        "station depths n lower median upper | count bounds by threshold 1160, 1560 for endpoints then interpolated quantiles"
    )
    for title, n, a, m, b, ratio, depths in rows:
        counts = [
            extrema(n, a, m, b, gap, tail)
            for tail in [0, 0.025]
            for gap in [1160, 1560]
        ]
        assert counts == [
            extrema(n, a, m, b, gap, tail, 0)
            for tail in [0, 0.025]
            for gap in [1160, 1560]
        ]
        print(title, depths, n, a, m, b, *counts, flush=True)
        result.append(counts)
    x, y = np.array([[r[3], r[5]] for r in rows[:6]]).T
    r, p = spearmanr(x, y)
    tests = np.array([spearmanr(x, t).statistic for t in permutations(y)])
    print(
        "age vs current/historical ratio, r, asymptotic p, exact abs tail of 720",
        round(r, 5),
        round(p, 5),
        sum(abs(tests) >= abs(r) - 1e-10),
    )
    print(
        "resolve tied .03 in either order",
        *[
            round(spearmanr(x, y + np.eye(6)[2] * d).statistic, 5)
            for d in [-0.001, 0.001]
        ],
    )
    return rows, np.array(result)


def plot(rows, result, path):
    import matplotlib.pyplot as plt

    fig, axes = plt.subplots(1, 2, sharey=True, figsize=(10, 5.3), layout="constrained")
    for j, ax in enumerate(axes):
        for i, row in enumerate(rows):
            n = row[1]
            for k, col in enumerate(["#a94b21", "#126668"]):
                lo, hi = result[i, 2 * k + j] * 200 / (n * (n - 1))
                y = i + 0.10 * (2 * k - 1)
                ax.plot(
                    [lo, hi],
                    [y, y],
                    marker="o",
                    ms=4,
                    color=col,
                    lw=2,
                    label=["Endpoints", "Percentiles"][k] if i == 0 else None,
                )
        ax.axhline(5.5, color="#ccd6d9", lw=1)
        ax.set(
            xlim=(-2, 90),
            ylim=(9.6, -0.6),
            xlabel="Possible share of pairs (%)",
            title=f"At least {[1160, 1560][j]:,} years apart",
        )
        ax.spines[["left", "right", "top"]].set_visible(False)
        ax.tick_params(axis="y", length=0)
    axes[0].set_yticks(
        range(10),
        [r[0] + ("  soft" if i < 6 else "  hard") for i, r in enumerate(rows)],
    )
    axes[1].legend(frameon=False, loc="lower right")
    fig.savefig(path, dpi=160)


if __name__ == "__main__":
    plot(*main(Path(sys.argv[1])), sys.argv[2])

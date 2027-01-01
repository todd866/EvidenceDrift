"""Poisson tract-count experiment for early modern human ancestry in Neanderthals."""

from pathlib import Path
import sys
import numpy as np
from neandreturn import read


def tracts(t, age, frac, edges):
    # 60 Morgans diploid, length measured in cM, time in ka.
    g = (np.asarray(t) - age) * 40
    assert (g > 0).all()
    tail = 60 * frac * g[..., None] * np.exp(-g[..., None] * edges / 100)
    return tail[..., :-1] - tail[..., 1:]


def contrast(a, b):
    return ((np.sqrt(a) - np.sqrt(b)) ** 2).sum(axis=-1)


def ceiling(d):
    return (1 + np.sqrt(-np.expm1(-d))) / 2


def simulate(a, b, seed, n=10000):
    # Equal-prior optimal accuracy via posterior confidence under a 50/50 mixture.
    rng = np.random.default_rng(seed)
    keep = (a + b) > 1.0e-14
    a, b = a[keep], b[keep]
    logratio = np.log(a / b)
    v = []
    for mean in (a, b):
        for start in range(0, n, 500):
            obs = rng.poisson(mean, (min(n - start, 500), len(a)))
            ll = obs @ logratio - (a - b).sum()
            v.extend(1 / (1 + np.exp(-np.abs(ll))))
    return np.mean(v), np.std(v) / np.sqrt(len(v))


def interval(lo, hi, n):
    x, w = np.polynomial.legendre.leggauss(n)
    return (lo + hi) / 2 + x * (hi - lo) / 2, w / 2


def run(lo, hi, cut=0.05, step=0.005, n=32, background=True):
    edges = np.r_[np.arange(cut, 2.0, step), np.inf]
    t, w = interval(lo, hi, n)
    grid = np.arange(lo, hi + 0.01, 0.1)
    target = []
    alternatives = []
    counts = []
    for age in [52, 80]:
        base = tracts(200, age, 0.05, edges) if background else 0
        y = w @ tracts(t, age, 0.005, edges)
        counts.append([y.sum(), np.sum(base)])
        target.append(y + base)
        alternatives.append(tracts(grid, age, 0.005, edges) + base)
    both = np.concatenate(target)
    candidates = np.column_stack(alternatives)
    d = contrast(both, candidates)
    j = d.argmin()
    return (
        grid,
        j,
        both,
        candidates,
        d,
        np.array(counts),
        np.array([contrast(y, x) for y, x in zip(target, alternatives)]),
    )


def main(root, out):
    *_, scores = read(root)
    assert [max(s, key=s.get) for s in scores] == [(100, 0.5), (120, 0.5)]
    print(
        "lo hi, older contribution included, cutoff cM, closest pulse ka, D, accuracy bound, Monte Carlo estimate, SE, expected later/older counts at ages 52 then 80"
    )
    chart = []
    for lo, hi in [(100, 120), (96, 130), (94, 126)]:
        for bg in [True, False]:
            for cut in [0, 0.05, 0.10]:
                grid, j, y, x, d, counts, parts = run(lo, hi, cut, background=bg)
                est, se = simulate(y, x[j], int(lo * 1000 + bg * 100 + cut * 100))
                print(
                    lo,
                    hi,
                    bg,
                    cut,
                    round(grid[j], 1),
                    round(d[j], 6),
                    round(ceiling(d[j]), 5),
                    round(est, 5),
                    round(se, 6),
                    *counts.ravel().round(1),
                )
                if cut == 0.05 and bg:
                    print("separate closest dates", *grid[parts.argmin(1)].round(1))
                    for date in (100, 120):
                        k = np.abs(grid - date).argmin()
                        print(
                            "coarse pulse ka, accuracy",
                            date,
                            round(simulate(y, x[k], lo + date)[0], 5),
                        )
                    for bursts in [2, 3]:
                        times, _ = interval(lo, hi, bursts)
                        z = run(lo, hi, cut, n=bursts)[2]
                        print(
                            "matched bursts ka, D, accuracy bound, estimate",
                            *times.round(3),
                            round(contrast(y, z), 9),
                            round(ceiling(contrast(y, z)), 6),
                            round(simulate(y, z, lo + bursts)[0], 6),
                        )
                    mid = len(grid) // 2
                    print(
                        "midpoint, bound, estimate",
                        round(grid[mid], 1),
                        round(ceiling(d[mid]), 5),
                        round(simulate(y, x[mid], lo)[0], 5),
                    )
                    print(
                        "accuracy bounds by independent copies",
                        *ceiling(d[j] * np.array([1, 2, 5, 10, 20])).round(4),
                    )
                    print("fine bin and quadrature checks")
                    for step, n in [(0.001, 32), (0.005, 64)]:
                        g, k, _, _, df, _, _ = run(lo, hi, cut, step, n)
                        print(step, n, round(g[k], 1), round(ceiling(df[k]), 6))
                    if lo != 94:
                        chart.append((lo, hi, grid, d, parts))
    plot(chart, out)


def plot(chart, out):
    import matplotlib.pyplot as plt

    fig, axes = plt.subplots(1, 2, figsize=(10, 4.4), layout="constrained", sharey=True)
    for ax, (lo, hi, t, d, parts) in zip(axes, chart):
        for line, label, col in zip(
            [d, *parts],
            ["Both samples", "Sample aged 52 ka", "Sample aged 80 ka"],
            ["#182d45", "#b24720", "#13776b"],
        ):
            ax.plot(t, 100 * ceiling(line), label=label, color=col, lw=2.2)
        ax.set_xticks(np.arange(lo, hi + 1, 5) if lo == 100 else np.arange(100, 131, 5))
        ax.axvline((lo + hi) / 2, color="gray", ls=":", lw=1)
        ax.set(
            title=f"Contact from {hi} to {lo} ka",
            xlabel="Date of competing pulse (ka)",
            ylim=(48, 101),
        )
        ax.spines[["top", "right"]].set_visible(False)
    axes[0].set_ylabel("Upper bound on correct choices (%)")
    fig.legend(
        *axes[0].get_legend_handles_labels(),
        loc="outside lower center",
        ncol=3,
        frameon=False,
    )
    fig.savefig(out, dpi=160)


if __name__ == "__main__":
    main(Path(sys.argv[1]), sys.argv[2])

"""Detection versus joint recovery from Li et al. (2024), tables S8-S12."""

from pathlib import Path
import sys, hashlib, re
import numpy as np
import pymupdf
from itertools import product


def read(root):
    file = root / "li.pdf"
    assert (
        hashlib.sha256(file.read_bytes()).hexdigest()
        == "635917460799fe4c6a2b019208243fd384566b3979580cc2cf0e6b33e7727343"
    )
    with pymupdf.open(file) as d:
        pages = [d[i].get_text() for i in range(42, 47)]
    matrices = []
    for page, n in zip(pages, [10, 9, 6]):
        vals = [
            int(s.replace(".", ""))
            for line in page.splitlines()
            if re.fullmatch(r"[01]\.\d\d", s := line.strip())
        ]
        assert len(vals) == n * 10
        matrices.append(np.array(vals).reshape(n, 10))
    power, amount, time = matrices
    assert np.array_equal(amount[0], time[0]) and np.array_equal(
        100 - time[0], power[0]
    )
    assert np.all(np.diff(power, axis=0) <= 0)
    assert "≥5.0\n<0.0002" in re.sub(" +", "", pages[3])
    scores = []
    for part in pages[4].split("BF ")[-2:]:
        found = re.findall(r"(?m)^([0-9]+)\s+([0-9]+\.\d+)%\s+([0-9]+)\s*$", part)
        scores.append({(int(t), float(a)): int(b) for b, a, t in found})
    assert list(map(len, scores)) == [12, 5]
    return power, amount, time, scores


def span(p, n=300):
    # All counts rounding within half a printed percentage point.
    return max(0, (n * (2 * int(p) - 1) + 199) // 200), min(
        n, (n * (2 * int(p) + 1)) // 200
    )


def possible(column, idx, null, n=300):
    bounds = [span(p, n) for p in column]
    rest = [v for j, v in enumerate(bounds) if j not in [0, idx]]
    lo = max(bounds[idx][0], n - null - sum(b for a, b in rest))
    hi = min(bounds[idx][1], n - null - sum(a for a, b in rest))
    return range(lo, hi + 1)


def recovery(p, a, t, ai, ti, n=300):
    # Null outcomes are shared across both marginal tables.
    limits = []
    for null in range(span(a[0], n)[0], span(a[0], n)[1] + 1):
        m = n - null
        if not span(p[0], n)[0] <= m <= span(p[0], n)[1]:
            continue
        for x, y in product(possible(a, ai, null, n), possible(t, ti, null, n)):
            lo = max(0, x + y - m)
            hi = min(x, y)
            l, h = span(p[8], n)
            if l <= m:
                limits.append([lo, hi, max(0, lo + l - m), min(hi, h)])
    assert limits
    b = np.array(limits)
    return [b[:, k].min() if k % 2 == 0 else b[:, k].max() for k in range(4)]


def report(root):
    power, amount, time, scores = read(root)
    print(
        "ka, percent, BF>1, BF>=5, correct time, correct fraction (percentages), joint min max, joint with BF>=5 min max (counts of 300)"
    )
    rows = []
    for j in range(10):
        ti = j // 2 + 1
        ai = j % 2 + 1
        v = recovery(power[:, j], amount[:, j], time[:, j], ai, ti)
        print(
            40 + 20 * ti,
            ai * 0.25,
            power[0, j],
            power[8, j],
            time[ti, j],
            amount[ai, j],
            *v,
        )
        rows.append([power[8, j], time[ti, j], amount[ai, j], v[0] / 3, v[1] / 3])
    print(
        "when no threshold-5 false positives in 5000 independent trials, 95% upper limit",
        round(1 - 0.05 ** (1 / 5000), 7),
    )
    print("shared high-scoring settings", sorted(scores[0].keys() & scores[1].keys()))
    for name, s in zip(["Vindija", "Chagyrskaya"], scores):
        assert min(s.values()) >= 20
        top = max(s, key=s.get)
        mass = sum(s.values())
        print(
            name,
            "peak",
            top,
            s[top],
            "sum",
            mass,
            "peak share among listed",
            round(s[top] / mass, 4),
        )
        print(
            "equal grid mean ratio lower and upper limit treating displayed ratios as exact",
            mass / 40,
            (mass + 20 * (40 - len(s))) / 40,
        )
        print(
            "compatible positive null counts at 300 per model if ratios rounded to nearest integer",
            [k for k in range(1, 301) if (s[top] - 0.5) * k <= 300],
        )
    return np.array(rows)


def plot(rows, out):
    import matplotlib.pyplot as plt

    fig, ax = plt.subplots(1, 2, figsize=(10, 4.7), layout="constrained", sharey=True)
    for k, b in enumerate(ax):
        y = rows[k::2]
        dates = np.arange(60, 141, 20)
        b.fill_between(
            dates,
            y[:, 3],
            y[:, 4],
            color="#e5c7a6",
            label="Both correct, possible range",
        )
        for col, label, color, marker in [
            (0, "Detect at BF ≥ 5", "#18456a", "o"),
            (1, "Correct date", "#00766a", "s"),
            (2, "Correct fraction", "#a33825", "^"),
        ]:
            b.plot(
                dates, y[:, col], color=color, marker=marker, label=label, lw=2, ms=6
            )
        b.set(
            xticks=dates,
            ylim=(-3, 104),
            xlabel="Simulated second pulse (thousand years ago)",
            title=f"{(k + 1) * 0.25:.2f}% simulated contribution",
        )
        b.spines[["top", "right"]].set_visible(False)
    ax[0].set_ylabel("Share of simulations (%)")
    fig.legend(
        *ax[0].get_legend_handles_labels(),
        loc="outside lower center",
        ncol=4,
        frameon=False,
        fontsize=9,
    )
    fig.savefig(out, dpi=160)


if __name__ == "__main__":
    plot(report(Path(sys.argv[1])), sys.argv[2])

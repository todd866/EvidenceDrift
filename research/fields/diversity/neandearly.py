"""Recompute mixture shape and affinity contrasts in Iasi et al. v1."""

import hashlib
from math import sqrt, exp, erfc, pi, isclose
from pathlib import Path
import sys
import openpyxl


def tail(lr, df):
    z = sqrt(max(0, lr) / 2)
    assert df in (1, 3)
    return erfc(z) + (2 * z * exp(-z * z) / sqrt(pi) if df == 3 else 0)


def critical(d):
    if d <= 2:
        return 0.5
    z = 2 / (d + sqrt(d * d - 4))
    odds = (d - z) / z * exp(d * z - d * d / 2)
    return odds / (1 + odds)


def read(path):
    assert (
        hashlib.sha256(path.read_bytes()).hexdigest()
        == "47e22148602dd77b7bec710fc07c0867c5198cd77a46a5c161703a5919a385b7"
    )
    book = openpyxl.load_workbook(path, read_only=True, data_only=True)

    def table(n):
        (sheet,) = [s for s in book if s.title.startswith(f"table S{n} ")]
        return [r for r in list(sheet.values)[2:] if len(r) > 6 and r[0]]

    fits, estimates = table(14), table(16)
    book.close()
    assert len(fits) == 18 and len(estimates) == 136
    return fits, estimates


def audit(fits, estimates):
    print("cluster method n d weight threshold peaks LR p1 p3 printed")
    for r in fits:
        a, b, s, t, w = r[5:10]
        assert s == t and a < b
        d = (b - a) / s
        lr = 2 * (r[4] - r[10])
        assert abs(lr - r[11]) < 1e-8
        assert abs(tail(lr, 3) - r[12]) < 1e-8
        print(
            *r[:2],
            int(r[13]),
            *(
                f"{v:.6g}"
                for v in [
                    d,
                    w,
                    critical(d),
                    1 + int(min(w, 1 - w) > critical(d)),
                    lr,
                    tail(lr, 1),
                    tail(lr, 3),
                    r[12],
                ]
            ),
        )
    for label, pivot in [("Populations", "WEur"), ("Superpopulations", "WEurCAS")]:
        rows = {(r[1], r[2]): r[3] for r in estimates if r[0] == "Intercepts " + label}
        diffs = [
            r
            for r in estimates
            if r[0].startswith("Differences") and r[0].endswith(" " + label)
        ]
        assert len(rows) == len(diffs) + 4
        for r in diffs:
            assert isclose(rows[r[1], r[2]] - rows[pivot, r[2]], r[3], abs_tol=1e-10)
        print(label, "ALT CHA DEN VIN VIN_minus_ALT")
        for pop in sorted({p for p, k in rows}, key=lambda p: -rows[p, "ALT"]):
            vals = [rows[pop, k] for k in ("ALT", "CHA", "DEN", "VIN")]
            assert isclose(sum(vals), 1)
            print(pop, *(f"{x:.5f}" for x in vals + [vals[-1] - vals[0]]))
        for r in diffs:
            if r[1] == "EarlyOoA":
                print("early minus", pivot, r[2], *(f"{r[i]:.5f}" for i in [3, 5, 6]))


def draw(fits, dest):
    import matplotlib.pyplot as plt
    import numpy as np

    fig, axes = plt.subplots(
        2, 2, figsize=(9, 5.3), width_ratios=[1.6, 1], layout="constrained"
    )
    fig.suptitle("Early modern humans  /  Matching the Chagyrskaya genome", fontsize=15)
    for pair, r in zip(axes, [r for r in fits if r[0] == "EarlyOoA"]):
        a, b, s, t, w = r[5:10]
        x = np.linspace(0.30, 1, 5001)
        low = w * np.exp(-0.5 * ((x - a) / s) ** 2) / (sqrt(2 * pi) * s)
        total = low + (1 - w) * np.exp(-0.5 * ((x - b) / s) ** 2) / (sqrt(2 * pi) * s)
        for ax in pair:
            ax.fill_between(x, low, color="#f4b35a", label="Lower component")
            ax.plot(x, total, color="#125760", lw=2, label="Fitted density")
            ax.spines[["top", "right"]].set_visible(False)
            ax.set_ylim(bottom=0)
        pair[0].set_title(
            f"{r[1]}   ·   {int(r[13])} segments   ·   {100 * w:.2f}% lower component",
            loc="left",
            fontsize=11,
        )
        pair[0].set_ylabel("Density")
        pair[1].set(xlim=(0.30, a + 0.08), ylim=(0, 2 * max(low)))
        pair[1].set_title("Lower tail enlarged", loc="left", fontsize=11)
    axes[0, 0].legend(frameon=False, fontsize=9)
    fig.supxlabel("Fraction of matching sites", fontsize=11)
    fig.savefig(dest, dpi=150)


if __name__ == "__main__":
    fits, estimates = read(Path(sys.argv[1]))
    audit(fits, estimates)
    draw(fits, sys.argv[2])

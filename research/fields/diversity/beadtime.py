"""Calendar separation of specimens, without pooling levels or assuming contact."""

import hashlib
import sys
from pathlib import Path

import numpy as np

from torfawaz import Y, calibrate

# Higham et al. 2011 Table 3. The last assay was flagged by their model.
BONES = [
    ("21585", 28180, 270),
    ("21586", 28230, 290),
    ("21587", 28150, 290),
    ("21588", 28250, 280),
    ("X-2225-38", 26780, 280),
]


def curve(root, name, digest):
    p = root / (name + ".14c")
    if hashlib.sha256(p.read_bytes()).hexdigest() != digest:
        raise ValueError(name)
    data = np.loadtxt(p, delimiter=",", usecols=(0, 1, 2))[::-1]
    assert data[0, 0] == 0 and data[-1, 0] == 55000 and (np.diff(data[:, 0]) > 0).all()
    return tuple(np.interp(Y, data[:, 0], v) for v in data.T[1:])


def proximity(p, q, k):
    # X~p shell age and Z~q bone age in calendar BP. Sum over |Z-X| <= k.
    cdf = np.r_[0, q.cumsum()]
    i = np.arange(len(p))
    return p @ (cdf[np.minimum(i + k + 1, len(q))] - cdf[np.maximum(i - k, 0)])


def quant(p):
    return np.searchsorted(p.cumsum(), [0.023, 0.5, 0.977])


def plot(sea, qs, out):
    import matplotlib.pyplot as plt

    fig, ax = plt.subplots(figsize=(8, 4.6))
    for j, (key, q) in enumerate(qs.items()):
        y = 4 - j
        ax.fill_between(
            Y / 1000,
            y,
            y + 0.78 * q / q.max(),
            color="#256675" if j < 4 else "#b36837",
            alpha=0.9,
        )
    for dr, style in [(0, "-"), (-500, "--"), (500, ":")]:
        p = calibrate(sea, 27680, 270, dr)
        ax.plot(
            Y / 1000,
            5 + 0.86 * p / p.max(),
            style,
            color="#802945",
            lw=1.6,
            label=f"ΔR {dr:+d}",
        )
    ax.set_yticks(range(6), ["OxA-" + k for k in reversed(qs)] + ["Cro-Magnon shell"])
    ax.set(
        xlim=(29.5, 33.8),
        ylim=(-0.15, 6),
        xlabel="Thousands of calendar years before present    →    older",
    )
    ax.grid(axis="x", color="#cdcac4", alpha=0.5)
    ax.spines[["left", "right", "top"]].set_visible(False)
    ax.tick_params(length=0, pad=6)
    ax.legend(loc="upper right", frameon=False, ncol=1, fontsize=8)
    ax.set_title(
        "Four Pataud bones cluster earlier than the dated shell",
        loc="left",
        pad=10,
        weight="bold",
    )
    fig.tight_layout()
    fig.savefig(out, dpi=160)


def main(root):
    sea = curve(
        root,
        "marine20",
        "3ce3741050016b6febeced357c334df39cf75356c28d4ae8e1c935be5ee3f168",
    )
    land = curve(
        root,
        "intcal20",
        "974a66649f2ac8a53e6c99e256b019ac6982f999b12dcf7193162d4c1c09168e",
    )
    qs = {name: calibrate(land, age, sigma) for name, age, sigma in BONES}
    plot(sea, qs, sys.argv[2])
    print("IntCal20 Level 5 bones, quantiles 2.3/50/97.7 cal BP")
    for name, q in qs.items():
        print(name, *quant(q))
    print("Beta-157439 shell | offset | quantiles | mass in published Marine20 range")
    for dr in [-1000, -500, 0, 500, 1000]:
        p = calibrate(sea, 27680, 270, dr)
        print("shell", dr, *quant(p), round(float(sum(p[30396:31510])), 4))
        print("OxA | P(bone older) | within 100 / 500 / 1000 calendar years")
        for name, q in qs.items():
            print(
                name,
                *[
                    f"{v:.4f}"
                    for v in [
                        p @ (1 - q.cumsum()),
                        *(proximity(p, q, k) for k in (100, 500, 1000)),
                    ]
                ],
            )


if __name__ == "__main__":
    main(Path(sys.argv[1]))

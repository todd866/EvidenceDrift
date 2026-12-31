"""Generate the collaboration figure from the recorded experiments."""

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.ticker import PercentFormatter

root = Path(__file__).parent
rows = [
    s.split()
    for s in (root / "results.txt").read_text().splitlines()
    if s.startswith("reinforcement")
]
lines = (root / "voxel.txt").read_text().splitlines()
labels = ["Frontal", "Upward", "Downward", "Lateral", "Molar", "Premolar"]
ink = "#17324a"
teal = "#007c78"
rust = "#ba4b21"
plt.rcParams.update(
    {
        "text.color": ink,
        "axes.labelcolor": ink,
        "xtick.color": ink,
        "ytick.color": ink,
        "font.size": 10,
    }
)
fig, axes = plt.subplots(1, 3, figsize=(13.6, 5.5))
fig.subplots_adjust(left=0.085, right=0.97, bottom=0.24, top=0.69, wspace=0.5)
fig.text(
    0.03,
    0.91,
    "Where does the load go when a jaw changes shape?",
    fontsize=20,
    weight="bold",
)
fig.text(
    0.03,
    0.835,
    "A and B   /   Synthetic frame, same volume in each pair. Dots show medians and lines span the simulated range.",
    fontsize=11,
)
fig.text(
    0.03,
    0.782,
    "C   /   One CT segmentation, widened by 10% with compensating depth reduction. Points show individual model contrasts.",
    fontsize=11,
)
for ax in axes:
    ax.axvline(0, color="#87929a", lw=1, ls="--")
    ax.spines[:].set_visible(False)
    ax.tick_params(length=0, pad=5)
    ax.grid(axis="y", color="#e4eaee")
    ax.set_axisbelow(True)
    ax.xaxis.set_major_formatter(PercentFormatter(100, 0))
for ax, key, title in zip(
    axes[:2],
    ["equal", "spare_neck"],
    ["A   Rescale all segments", "B   Preserve neck radius"],
):
    ax.set_title(title, loc="left", size=12, weight="bold", pad=12, color=ink)
    for metric, color, offset in [("anterior", teal, -0.12), ("peak", rust, 0.12)]:
        data = np.array(
            [list(map(float, r[-3:])) for r in rows if r[1] == metric and r[2] == key]
        )
        y = np.arange(6) + offset
        ax.hlines(y, data[:, 0], data[:, 2], color=color, lw=2)
        ax.scatter(data[:, 1], y, color=color, s=34)
    ax.set(
        yticks=np.arange(6),
        yticklabels=labels,
        ylim=(5.6, -0.6),
        xlim=(-43, 48),
        xticks=[-40, -20, 0, 20, 40],
    )
    ax.set_xlabel("Change in peak normal stress", labelpad=9)
ax = axes[2]
ax.set_title(
    "C   Widen the CT geometry", loc="left", size=12, weight="bold", pad=12, color=ink
)
for j, color, offset in [(1, teal, -0.09), (4, rust, 0.09)]:
    vals = [
        100 * (float(lines[i + 18].split()[j]) / float(lines[i].split()[j]) - 1)
        for i in range(2, 6)
    ]
    ax.scatter(vals, np.arange(4) + offset, color=color, s=34)
ax.set(
    yticks=np.arange(4),
    yticklabels=labels[:3] + ["Chewing"],
    ylim=(3.45, -0.45),
    xlim=(-26, 31),
    xticks=[-20, 0, 20],
)
ax.set_xlabel("Change in local 99th percentile stress", labelpad=9)
fig.text(0.035, 0.095, "●   Anterior region", color=teal, weight="bold")
fig.text(
    0.225,
    0.095,
    "●   Whole-frame peak (A, B) or neck region (C)",
    color=rust,
    weight="bold",
)
fig.text(
    0.035,
    0.036,
    "A and B vary anterior reinforcement. C varies proportions and uses von Mises stress. All outputs are mechanical responses. Injury probabilities remain unknown.",
    size=9,
)
fig.savefig(root / "loads.png", dpi=150)

"""Draw the local sensitivity of the geographic inclusion rule."""

import sys
from pathlib import Path
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from linkscore import sensitivity, sharing, score, inputs


def plot(root, file, out):
    import io, contextlib

    with contextlib.redirect_stdout(io.StringIO()):
        rows = sensitivity(root)
    shares = inputs(root)[1]
    blocks = np.load(file)["counts"]
    fig, ax = plt.subplots(1, 2, figsize=(11, 4.7))
    ink = "#173644"
    teal = "#007972"
    amber = "#bc5119"
    for a, title in zip(ax, ["Published groups", "Simulated comparisons"]):
        a.spines[:].set_visible(False)
        a.tick_params(length=0, colors=ink, pad=7)
        a.set_title(title, loc="left", fontsize=15, weight="bold", color=ink, pad=16)
        a.set_axisbelow(True)
        a.grid(axis="x", color="#e0e6ea")
    a = ax[0]
    for i, (name, delta) in enumerate(rows):
        a.hlines(3 - i, 0, 100 * delta, color=teal, lw=3)
        a.plot(100 * delta, 3 - i, "o", color=teal)
        a.text(100 * delta + 0.05, 3 - i, f"{100 * delta:.3f}", va="center", color=ink)
    a.set(
        yticks=range(4),
        yticklabels=[n.split("_")[0] for n, v in rows[::-1]],
        xlim=(0, 1.52),
        ylim=(-0.6, 3.6),
    )
    a.set_xlabel(
        "Increase in basal share to reach the cutoff\n(percentage points)",
        labelpad=11,
        color=ink,
    )
    b = ax[1]
    for i in [0, 1]:
        d = sharing(blocks[:, i].sum(0, keepdims=True), "reference")
        for j, method in enumerate(["givenB", "proxy"]):
            k, w = score(d, shares, method)
            count = int((w[0, :4] >= 0.75).sum() * (w[0, 4:] >= 0.75).sum())
            y = 3.5 - 2.5 * i - j
            color = [teal, amber][j]
            b.barh(y, count, height=0.58, color=color)
            b.text(
                count - 0.35,
                y,
                str(count),
                ha="right",
                va="center",
                color="white",
                weight="bold",
            )
    b.set(
        yticks=[0, 1, 2.5, 3.5],
        yticklabels=["Estimated", "Given", "Estimated", "Given"],
        xlim=(0, 16),
        xticks=[0, 4, 8, 12, 16],
        ylim=(-0.6, 4.7),
    )
    for i, label in enumerate(["Archived rate", "Alternative rate"]):
        b.text(0, 4.0 - i * 2.5, label, weight="bold", color=ink)
    b.set_xlabel(
        "Pairs retained out of 16 when basal share\nis given or estimated",
        labelpad=11,
        color=ink,
    )
    fig.subplots_adjust(left=0.14, right=0.97, top=0.85, bottom=0.22, wspace=0.47)
    fig.savefig(out, dpi=150)


if __name__ == "__main__":
    plot(Path(sys.argv[1]), sys.argv[2], sys.argv[3])

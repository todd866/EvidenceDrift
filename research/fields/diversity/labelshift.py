"""Audit published aggregate panels without using individual biobank data."""

import hashlib
import re
import sys
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pymupdf

# Figure 3 C,D manual transcription. Original panel order for both axes.
PANELS = np.array(
    [
        [
            [2824, 8, 61, 3, 69],
            [4, 20768, 441, 15, 54],
            [23, 520, 16076, 583, 100],
            [6, 4, 214, 19715, 61],
            [108, 584, 1464, 813, 602],
        ],
        [
            [8876, 8, 214, 24, 292],
            [34, 7371, 0, 3, 233],
            [43, 0, 1432, 1, 26],
            [5, 0, 0, 9904, 91],
            [272, 176, 17, 366, 2008],
        ],
    ]
)


def load(root):
    for suffix, digest in [
        ("txt", "f47ee9d69d0c1589dfd7516d2adc996a8c0fe5d490007472315f937360634862"),
        ("pdf", "cc0741a814455c0505a738c8317bfb2b01833d5955da57f32856476b9ef7c62d"),
    ]:
        assert (
            hashlib.sha256((root / f"pharm86.{suffix}").read_bytes()).hexdigest()
            == digest
        )
    text = (root / "pharm86.txt").read_text()
    n = np.array(
        [
            [int(v.replace(",", "")) for v in line.strip().split("\t")[1:]]
            for line in text.splitlines()
            if line.startswith("N\t")
        ]
    )
    assert np.array_equal(n[:, 0], PANELS.sum((1, 2)))
    assert np.array_equal(
        n[:, 1:],
        np.stack(
            [PANELS[0].sum(1)[[0, 1, 2, 4, 3]], PANELS[1].sum(1)[[0, 2, 1, 4, 3]]]
        ),
    )
    names = re.findall(r"^chr\d+:\d+:[ACTG]:[ACTG]\t(rs\d+)", text, re.MULTILINE)
    assert len(names) == 20
    with pymupdf.open(root / "pharm86.pdf") as doc:
        pix = pymupdf.Pixmap(doc, doc[8].get_images()[0][0])
        a = np.frombuffer(pix.samples, np.uint8).reshape(1101, 984, 3)
    bars = []
    for base in [225, 397, 570, 743, 916]:
        for first in [119, 326, 534, 741]:
            heights = []
            for x in first + 31 * np.arange(5):
                # Pixel rows with dark horizontal strokes at the bar centre.
                dark = (
                    np.median(a[base - 108 : base + 3, x - 6 : x + 7].max(2), axis=1)
                    < 140
                )
                yy = np.flatnonzero(dark) - 108
                assert abs(yy[-1]) <= 2
                top = yy[yy <= yy.min() + 2].mean()
                heights.append(max(0, -top / 129.5))
            bars.append(heights)
    examples = []
    for line in text.splitlines():
        if "predicts " in line and "more adverse" in line:
            name = re.search(r"variant (rs\d+)", line)[1]
            p, q = [float(v) / 100 for v in re.findall(r"(\d+\.\d+)%", line)]
            delta = int(re.search(r"predicts (\d+)", line)[1])
            examples.append((name, p, q, "recessive" in line, delta))
    assert len(examples) == 4
    return names, np.array(bars), examples


def between(p, w):
    m = p @ w
    return ((p - m[:, None]) ** 2 @ w) / (m * (1 - m))


def limits(p, w, e):
    # Sum pairwise squared differences, bounding each pair separately.
    lo, hi = np.maximum(0, p - e), np.minimum(1, p + e)
    low = np.zeros(len(p))
    high = low.copy()
    for i in range(len(w)):
        for j in range(i):
            a = lo[:, i] - hi[:, j]
            b = hi[:, i] - lo[:, j]
            low += w[i] * w[j] * np.maximum(0, np.maximum(a, -b)) ** 2
            high += w[i] * w[j] * np.maximum(a * a, b * b)
    x, y = lo @ w, hi @ w
    peak = np.clip(0.5, x, y)
    return low / (peak * (1 - peak)), high / np.minimum(x * (1 - x), y * (1 - y))


def genotype(p, rec):
    return p * p if rec else p * (2 - p)


def main(root, out):
    names, bars, examples = load(root)
    for nation, panel in zip(["US", "UK"], PANELS):
        recalls = panel.diagonal() / panel.sum(1)
        print(
            nation,
            panel.sum(),
            panel.trace(),
            "overall, equal weights, recalls (%)",
            *np.round(
                np.r_[panel.trace() / panel.sum(), recalls.mean(), recalls] * 100, 3
            ),
        )
    w = PANELS[0].sum(1)[[0, 1, 2, 4, 3]] / PANELS[0].sum()
    b = between(bars, w)
    eq = between(bars, np.ones(5) / 5)
    print(
        "Figure 4 approximate alternate frequencies in bar order Asian Black Hispanic multiple White | between shares sample / equal"
    )
    for name, row, k, l in zip(names, bars, b, eq):
        print(name, *np.round(row, 3), round(k, 4), round(l, 4))
    print("between share min median max", np.round(np.quantile(b, [0, 0.5, 1]), 4))
    lo, hi = limits(bars, w, 2 / 129.5)
    print(
        "two pixel outer bounds median low high max upper",
        np.round([np.median(lo), np.median(hi), max(hi)], 4),
    )
    print(
        "rs | reported frequencies | read risk allele bars | reported delta | recomputed per 1000 | 10 percentage point scenario"
    )
    for name, p, q, rec, delta in examples:
        pair = bars[names.index(name), [0 if name == "rs9923231" else 1, 4]]
        diff = abs(genotype(p, rec) - genotype(q, rec)) * 1000
        print(
            name,
            round(p, 3),
            round(q, 3),
            *np.round(1 - pair if rec else pair, 4),
            delta,
            round(diff, 4),
            round(diff * 0.1, 4),
        )
    fig, ax = plt.subplots(figsize=(8, 5.8))
    order = b.argsort()
    y = np.arange(20)
    ax.hlines(y, 0, b[order] * 100, color="#91bab7", lw=5)
    ax.scatter(
        eq[order] * 100, y, color="#904126", s=17, zorder=3, label="Equal group weights"
    )
    ax.scatter(
        b[order] * 100, y, color="#126662", s=26, zorder=3, label="Table 1 weights"
    )
    ax.set(
        yticks=y,
        yticklabels=np.array(names)[order],
        xlabel="Between-group share of single-allele variance (%)",
        xlim=(0, max(b.max(), eq.max()) * 110),
    )
    ax.set_title(
        "How much does the label explain at each selected marker?",
        loc="left",
        weight="bold",
        pad=12,
    )
    ax.spines[["top", "left", "right"]].set_visible(False)
    ax.tick_params(axis="y", length=0, labelsize=9)
    ax.legend(loc="lower right", frameon=False)
    fig.tight_layout()
    fig.savefig(out, dpi=135)


if __name__ == "__main__":
    main(Path(sys.argv[1]), sys.argv[2])

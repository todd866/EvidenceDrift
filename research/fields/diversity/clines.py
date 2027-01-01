"""Aggregate table audit and exact probabilities on an invented spatial gradient."""

import hashlib
import re
import sys
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pymupdf
from scipy.special import betainc


def counts(root):
    p = root / "tang84.pdf"
    assert (
        hashlib.sha256(p.read_bytes()).hexdigest()
        == "e87010f96a517e8ca927e2c40f1a4fec637f43646b5d0341860c8a21a78b8bb5"
    )
    with pymupdf.open(p) as doc:
        page = " ".join(doc[3].get_text().split())
    rows = re.findall(
        r"(CAU|AFR|HIS|CHI|JAP|OTH) ([0-9,]+) ([0-9,]+) ([0-9,]+) ([0-9,]+)", page
    )
    assert [r[0] for r in rows] == ["CAU", "AFR", "HIS", "CHI", "JAP", "OTH"]
    assert "6 (2 Chinese and 4 Japanese) (1.1%) of 567 subjects" in page
    return np.array([[int(v.replace(",", "")) for v in r[1:]] for r in rows])


def agreement(n, x):
    if n < 1 or n % 2 == 0:
        raise ValueError("use odd positive counts")
    return betainc((n + 1) // 2, (n + 1) // 2, 0.5 + 0.05 * np.abs(x))


def main(root, out):
    a = counts(root)
    major = a[:5].sum()
    print("all rows", a.sum(), "four broad labels", major, "other", a[-1].sum())
    print("broad agreement", a[:5].max(1).sum(), "of", major)
    print("without Chinese and Japanese rows", a[:3].max(1).sum(), "of", a[:3].sum())
    print(
        "D Hispanic share, broad denominator and all",
        a[2, 3],
        a[:5, 3].sum(),
        a[:, 3].sum(),
    )
    print(
        "Chinese/Japanese, one pooled label vs refit",
        a[3:5, 1].max(),
        567 - 6,
        "of",
        a[3:5, 1].sum(),
    )
    print("n | endpoints | halfway | near centre | uniform average")
    nodes, w = np.polynomial.legendre.leggauss(128)
    for n in (1, 11, 101, 501, 1001, 5001, 10001):
        avg = w @ agreement(n, (nodes + 1) / 2) / 2
        print(n, *np.round(agreement(n, [1, 0.5, 0.1]), 7), round(float(avg), 7))
    x = np.linspace(-1, 1, 1001)
    f, axes = plt.subplots(1, 2, figsize=(10, 4))
    left, right = axes
    left.plot(x, 50 + 5 * x, c="#1c6563", lw=3)
    left.scatter([-1, 1], [45, 55], s=55, c="#1c6563", clip_on=False)
    left.set(
        ylim=(40, 60), ylabel="Marker frequency (%)", title="One continuous gradient"
    )
    for n, col in [(1, "#42505d"), (101, "#ae541d"), (1001, "#1c6563")]:
        right.plot(
            x,
            100 * agreement(n, x),
            lw=2.2,
            color=col,
            label=f"{n:,} independent draw" + ("s" if n > 1 else ""),
        )
    right.set(
        ylim=(46, 103),
        ylabel="Correct side (%)",
        title="How often does the majority get it right?",
    )
    right.legend(
        frameon=False, loc="upper center", fontsize=8, bbox_to_anchor=(0.5, 0.98)
    )
    for ax in axes:
        ax.axvline(0, color="0.6", ls=":", zorder=-1)
        ax.set(
            xlim=(-1, 1),
            xticks=[-1, -0.5, 0, 0.5, 1],
            xlabel="Position along a hypothetical coast",
        )
        ax.spines[["right", "top"]].set_visible(False)
    f.tight_layout()
    f.savefig(out, dpi=130)


if __name__ == "__main__":
    main(Path(sys.argv[1]), sys.argv[2])

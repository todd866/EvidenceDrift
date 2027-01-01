"""Tabun Layer B, counts, mark recovery, and sensitivity to the skeletal denominator."""

import hashlib
import sys
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import openpyxl
from scipy.optimize import brentq
from scipy.stats import betabinom, binom

# Main Table 4. Rows B1 to B3, small then medium ungulates.
ALL = np.array([[81, 555], [81, 477], [147, 495]])
N = np.array([[71, 475], [75, 430], [131, 397]])
WEATHER = np.array([[26, 175], [20, 141], [15, 107]])
INSPECT = N.copy()
INSPECT[0, 0] = 70
GNAW = np.array([[0, 12], [3, 37], [6, 31]])
CUT = np.array([[0, 0], [0, 0], [0, 1]])
PERC = np.array([[0, 1], [0, 2], [1, 3]])
SHAFT = np.array([[17, 120], [9, 84], [23, 128]])
# Minimum animal units per region in the supplementary spreadsheet
GROUPS = [
    [0, 1, 2],
    [3],
    [4, 5, 6, 12],
    [7, 8, 13, 14],
    [9, 10, 11, 15, 16],
    [17],
    [18],
]


def inputs(root):
    p = root / "deer80.xlsx"
    if (
        hashlib.sha256(p.read_bytes()).hexdigest()
        != "b233718a8683055d50fb5d1a9f6489a04e07839c3a0ee42305220ebad8013ffc"
    ):
        raise ValueError(p)
    w = openpyxl.load_workbook(p, read_only=True, data_only=True)
    data = list(w["Table 4 SEF fig 7"].values)
    refs = list(w["Table 7 Taphonomy comparison"].values)
    w.close()
    assert refs[14][0] == "Qafzeh" and refs[20][4] == "C" and refs[4][0] == "Kebara"
    assert refs[9][6] == "<0.1%"
    return data, refs


def parts(data):
    profiles = []
    matches = 0
    for j in range(3):
        rows = data[2:-1]
        assert all(r[j * 6] == r[0] for r in rows)
        raw = np.array([[r[6 * j + k] or 0 for k in (1, 2, 3)] for r in rows])
        total = np.array(data[-1][6 * j + 1 : 6 * j + 3])
        print(
            "B",
            j + 1,
            "listed NISP,MNE",
            raw[:, :2].sum(0).astype(int),
            "printed",
            total,
            "gap",
            total - raw[:, :2].sum(0).astype(int),
        )
        v = raw[:, 2]
        peaks = np.array([v[g].max() for g in GROUPS])
        published = np.array([r[19 + j] for r in data[1:8]])
        print(
            "published minus reconstructed",
            np.round(published - peaks / peaks.max(), 4),
        )
        matches += sum(abs(published - peaks / peaks.max()) < 0.0051)
        profiles.append(peaks)
    print("S4 within rounding", matches, "of 21")
    a = np.array(profiles)
    for name, b in [
        ("head", a[:, :1]),
        ("largest nonhead", a[:, 1:].max(1, keepdims=True)),
        ("feet", a[:, 5:6]),
    ]:
        print("normalise", name)
        for row in a / b:
            print(*np.round(row, 3), "upper limb", round(float(row[3]), 3))
    return a


def rare(n, p, rho=0):
    # One latent retained mark probability for the whole assemblage.
    if not rho:
        return binom.cdf(1, n, p)
    t = (1 - rho) / rho
    return betabinom.cdf(1, n, p * t, (1 - p) * t)


def split_blocks():
    # Table 1 counts for all ungulates. A scale illustration, not animal IDs.
    for n, m in zip(N.sum(1), [13, 9, 17]):
        q, r = divmod(n, m)
        yield from [q + 1] * r + [q] * (m - r)


def grouped(ns, p, rho):
    # Independent deposits. Keep coefficients of z^0 and z^1 in the product
    # of their count generating functions.
    t = (1 - rho) / rho
    z, o = 1.0, 0.0
    for n in ns:
        a, b = betabinom.pmf([0, 1], int(n), p * t, (1 - p) * t)
        z, o = z * a, z * b + o * a
    return z + o


def marks(refs):
    for name, n, k in [
        ("cut", N, CUT),
        ("gnaw", N, GNAW),
        ("percussion", SHAFT, PERC),
        ("weather", INSPECT, WEATHER),
    ]:
        print(
            name,
            *[f"{x}/{y}" for x, y in zip(k.sum(1), n.sum(1))],
            f"total {k.sum()}/{n.sum()}",
        )
    print(
        "B3 single cut % for MU excluding teeth, both excluding teeth, both including teeth",
        np.round(100 / np.array([N[2, 1], N[2].sum(), ALL[2].sum()]), 4),
    )
    print(
        "remaining assessed if only heavily weathered or unassessed removed",
        (INSPECT - WEATHER).sum(),
    )
    for n in [N.sum(), N[:, 1].sum(), (INSPECT - WEATHER).sum(), N[2].sum()]:
        lim = brentq(lambda p, n=n: rare(n, p) - 0.05, 1e-8, 0.9)
        print(f"n={n} independent upper rate {100 * lim:.4f}%")
        for i in [14, 20, 4]:
            p = refs[i][6]
            print(
                f"{refs[i][0].strip()} p={p} P(<=1)={rare(n, p):.3g} retained fraction at boundary {lim / p:.4f}"
            )
    print("all rows if mean 2% with shared beta mixing")
    for rho in [0, 0.001, 0.005, 0.01, 0.02, 0.05, 0.1]:
        print(rho, f"{rare(N.sum(), refs[14][6], rho):.6g}")
    print(
        "rho crossing 5%",
        round(brentq(lambda r: rare(N.sum(), 0.02, r) - 0.05, 0.001, 0.2), 5),
    )
    for label, ns in [
        ("single", [N.sum()]),
        ("layer", N.sum(1)),
        ("row", N.ravel()),
        ("39 blocks", list(split_blocks())),
    ]:
        assert sum(ns) == N.sum()
        print(
            label,
            "rho 0.02 and 0.1, then 5% crossing",
            *[f"{grouped(ns, 0.02, r):.6g}" for r in (0.02, 0.1)],
            round(
                brentq(lambda r, ns=ns: grouped(ns, 0.02, r) - 0.05, 0.001, 0.9999), 4
            ),
        )
    print("independent cut and burn benchmark, marginal tails only; burn as log10")
    for i in [2, 3, 4, 6, 10, 14, 20, 22, 23]:
        site, _, _, _, layer, gnaw, cut, burn = refs[i][:8]
        print(
            site.strip(),
            layer,
            gnaw,
            cut,
            burn,
            f"{rare(N.sum(), cut):.3g}",
            f"{np.log10(1 - burn) * N.sum():.3f}",
        )


def plot(a, refs, out):
    fig, (ax, bx) = plt.subplots(1, 2, figsize=(10, 4.5))
    t = np.arange(3)
    for i, (name, denom, color) in enumerate(
        [("Head", a[:, 0], "#275e6b"), ("Metapodials", a[:, 5], "#be673f")]
    ):
        ax.bar(
            t + (i - 0.5) * 0.32, a[:, 3] / denom, width=0.31, label=name, color=color
        )
    ax.set(
        xticks=t,
        xticklabels=["B1", "B2", "B3"],
        ylabel="Upper limb / reference region",
        ylim=(0, 1.52),
    )
    ax.legend(frameon=False, fontsize=9, ncol=2)
    ax.set_title("Which bones set the scale?", loc="left", weight="bold")
    x = np.geomspace(0.01, 1, 200)
    for rho, color in [(0, "#275e6b"), (0.005, "#be673f"), (0.02, "#805079")]:
        bx.plot(
            100 * x,
            [rare(N.sum(), v * refs[14][6], rho) for v in x],
            label=f"ρ = {rho}",
            color=color,
            lw=2,
        )
    bx.set(
        xscale="log",
        xlabel="Fraction of Qafzeh cut rate retained (%)",
        ylabel="Probability of at most one cut specimen",
        ylim=(-0.02, 1.01),
    )
    bx.set_xticks([1, 5, 10, 20, 50, 100], ["1", "5", "10", "20", "50", "100"])
    bx.axhline(0.05, ls=":", color="#555555")
    bx.legend(frameon=False)
    bx.set_title("How surprising is one cut?", loc="left", weight="bold")
    for axis in (ax, bx):
        axis.spines[["top", "right"]].set_visible(False)
        axis.grid(axis="y", alpha=0.15)
    fig.tight_layout()
    fig.savefig(out, dpi=150)


if __name__ == "__main__":
    data, refs = inputs(Path(sys.argv[1]))
    a = parts(data)
    marks(refs)
    plot(a, refs, sys.argv[2])

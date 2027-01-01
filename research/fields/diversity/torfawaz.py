"""Tor Fawaz Table 4. Separate shell ages, assay offsets and transport dates."""

import hashlib
from pathlib import Path
import sys, re
import numpy as np
import pymupdf
from scipy.stats import chi2

D = 8033.0
Y = np.arange(55001)


def read(root):
    for name, digest in [
        ("tor.pdf", "76a205fe9d0cf69f27eb1a246be053ca529f24608486008f257d37ac4669297b"),
        (
            "marine20.14c",
            "3ce3741050016b6febeced357c334df39cf75356c28d4ae8e1c935be5ee3f168",
        ),
    ]:
        assert hashlib.sha256((root / name).read_bytes()).hexdigest() == digest
    with pymupdf.open(root / "tor.pdf") as doc:
        page = re.sub(r"[\s,]", "", doc[18].get_text())
    rows = []
    for chunk in page.split("JQ17-C")[1:]:
        ident = int(chunk[:2])
        layer = "surface" if "SurfaceSurface" in chunk else "B1"
        assert layer == "surface" or "B1" in chunk
        for match in re.finditer(
            r"(Beta|TKA)-(\d{6}|\d{5})(\d{5})±(\d{2,3})(\d{5})–(\d{5})(\d{5})±(\d{3})",
            chunk,
        ):
            lab, number, *values = match.groups()
            rows.append((ident, layer, lab, int(number), *map(int, values)))
    assert [r[3] for r in rows] == [
        477567,
        477911,
        22628,
        477912,
        477913,
        22629,
        480250,
        21073,
    ]
    data = np.loadtxt(root / "marine20.14c", delimiter=",", usecols=(0, 1, 2))[::-1]
    assert data[0, 0] == 0 and data[-1, 0] == 55000 and (np.diff(data[:, 0]) > 0).all()
    return rows, tuple(np.interp(Y, data[:, 0], v) for v in data.T[1:])


def calibrate(curve, t, se, dr=0):
    a, s = curve
    var = se**2 + s * s
    q = np.exp(-0.5 * (t - a - dr) ** 2 / var) / np.sqrt(var)
    return q / q.sum()


def homogeneity(t, s):
    w = 1 / s**2
    mean = w @ t / w.sum()
    q = w @ ((t - mean) ** 2)
    return mean, q, chi2.sf(q, len(t) - 1)


def mix(old, young):
    a, b = np.exp(-np.array([old, young]) / D)
    return (b - a) / (1 - a)


def main(root):
    rows, curve = read(root)
    t, s = np.array([r[4:6] for r in rows], float).T
    print(
        "fragment layer lab raw error printed bounds (young old) reconstructed quantiles 2.3/50/97.7 printed mass, 36-45 ka mass at offsets -500/0/500"
    )
    ps = []
    for ident, layer, lab, num, r, se, hi, lo, mid, sd in rows:
        p = calibrate(curve, r, se)
        ps.append(p)
        print(
            ident,
            layer,
            lab,
            r,
            se,
            lo,
            hi,
            *np.searchsorted(p.cumsum(), [0.023, 0.5, 0.977]),
            round(p[lo : hi + 1].sum(), 5),
            *[
                round(calibrate(curve, r, se, d)[36000:45001].sum(), 6)
                for d in [-500, 0, 500]
            ],
        )
    i = np.array([1, 4, 6])
    delta = t[i] - t[i + 1]
    err = np.hypot(s[i], s[i + 1])
    print("paired difference, combined error, ratio, required modern %, mass overlap")
    for j, d, e in zip(i, delta, err):
        print(
            rows[j][0],
            round(d),
            round(e, 2),
            round(d / e, 2),
            round(100 * mix(t[j], t[j + 1]), 4),
            f"{np.minimum(ps[j], ps[j + 1]).sum():.4g}",
        )
    print(
        "common offset estimate, Q, tail area",
        *["%.6g" % v for v in homogeneity(delta, err)],
    )
    print(
        "same radiocarbon age for three Pecten, C20 lab, mean, Q, tail area, shared printed interval (empty if reversed)"
    )
    for j in [4, 5]:
        idx = [0, 3, j]
        print(
            rows[j][2],
            *["%.6g" % v for v in homogeneity(t[idx], s[idx])],
            max(rows[k][7] for k in idx),
            min(rows[k][6] for k in idx),
        )
    print(
        "min extra symmetric error to cover all duplicate differences (years per assay at 1.96 combined SE)"
    )
    print(np.sqrt(np.maximum(0, (delta / 1.96) ** 2 - err**2) / 2).round(1))
    return rows, np.array(ps)


def lag(bounds):
    return max(0, max(lo for lo, hi in bounds) - min(hi for lo, hi in bounds))


def transport(rows):
    for j in [4, 5]:
        p = [(rows[k][7], rows[k][6]) for k in [0, 3, j]]
        print("minimum lag using printed bounds", rows[j][2], lag(p))
        for k in [1, 2]:
            print("include C18", rows[k][2], lag(p + [(rows[k][7], rows[k][6])]))


def plot(rows, ps, out):
    import matplotlib.pyplot as plt

    fig, (a, b) = plt.subplots(
        1,
        2,
        figsize=(10, 4.6),
        layout="constrained",
        gridspec_kw={"width_ratios": [1.25, 1]},
    )
    for ax, ids in [(a, list(range(8))), (b, [0, 3, 4, 5])]:
        ax.axvspan(36, 45, color="#edf4ee")
        labels = []
        for i, k in enumerate(ids):
            ident, layer, lab, _, _, _, hi, lo, *_ = rows[k]
            labels.append(f"C{ident}  {lab}")
            col = "#146b73" if lab == "Beta" else "#b5491c"
            ax.plot([lo / 1000, hi / 1000], [i, i], color=col, lw=3)
            if ax == b:
                ax.fill_between(
                    Y / 1000, i, i - 0.68 * ps[k] / ps[k].max(), color=col, alpha=0.45
                )
        ax.set_yticks(range(len(ids)), labels)
        ax.set_ylim(len(ids) - 0.45, -1)
        ax.spines[["left", "top", "right"]].set_visible(False)
        ax.set_xlabel("Thousands of calendar years before present")
    a.set_xlim(19, 46)
    a.set_title("All assays and the C2 age range")
    a.axhline(5.5, color="#848484", lw=0.8, ls="--")
    a.text(39, 6.6, "Surface", ha="center", color="#374b41")
    b.set_xlim(40, 43)
    b.set_title("Three scallop fragments from B1")
    b.axvspan(41.8, 42.2, color="#146b73", alpha=0.13)
    fig.savefig(out, dpi=160)


if __name__ == "__main__":
    rows, ps = main(Path(sys.argv[1]))
    transport(rows)
    plot(rows, ps, sys.argv[2])

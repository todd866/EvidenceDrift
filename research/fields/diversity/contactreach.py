"""When does the approach to a meeting change the least demanding site?"""

import hashlib
import re
import sys
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pymupdf

from contactland import POINTS, SETTINGS, km, rates, read, run, terrain

START = {
    "Alathar": (27.52, 39.40),
    "Qafzeh": (32.68, 35.30),
    "Lower Nile": (30.1, 31.25),
}
KEEP = [0, 1, 2, 3, 5, 6, 7, 8]
NAMES = [list(POINTS)[i] for i in KEEP[2:]]


def sediment(root):
    p = root / "aba8940_SM.pdf"
    assert (
        hashlib.sha256(p.read_bytes()).hexdigest()
        == "fd86a56257aad33798250bb7ffbaa386cca61828cd9724a8329ff07300b141c9"
    )
    with pymupdf.open(p) as doc:
        table = " ".join(doc[15].get_text().split())
        check = " ".join(doc[16].get_text().split())
    rows = re.findall(
        r"(?:PD6[012] )?([123]) CAM \((\d+)\) (\d+)±\d+ \d+±\d+ ([0-9.]+)±[0-9.]+ (\d+)±(\d+)",
        table,
    )
    a = np.array(rows, float).reshape(3, 3, 6)
    assert np.all(a[:, :, 0] == [1, 2, 3])
    # Rounded dose and dose rate must admit the printed age to its precision.
    dose, rate, age = (a[:, :, k] for k in [2, 3, 4])
    assert np.all((dose - 0.5) / (rate + 0.005) <= age + 0.5)
    assert np.all((dose + 0.5) / (rate - 0.005) >= age - 0.5)
    assert "Acceptable individual De values 14 16 15 16 32" in check
    assert np.array_equal(a[:, 2, 1], [15, 16, 32])
    for n, age, sd in a[[2, 1], 2][:, [1, 4, 5]].astype(int):
        assert re.search(rf"CAM \({n}\) [^C]*?{age}±{sd}", check)
    return a[[2, 1]]


def approach(d, y, x):
    # The cost surface for each meeting point is undirected.
    dist = d[2:]
    out = []
    for name, (a, b) in START.items():
        delta = np.where(np.isfinite(d[0]), km(y, x, a, b).ravel(), np.inf)
        k = delta.argmin()
        print(name, "snap", round(delta[k], 2), "approach", *np.round(dist[:, k], 1))
        out.append(dist[:, k])
    return np.array(out)


def score(after, dist, lead, ratio=1):
    return np.maximum(after, dist * 0.025 / (np.asarray(lead)[..., None] * ratio))


def winners(row):
    return "+".join(str(i) for i in np.flatnonzero(row <= row.min() + 1e-10))


def switches(after, d):
    # Changes are possible only where a descending approach curve
    # crosses a horizontal post-contact constraint.
    cuts = np.unique((d[:, None] * 0.025 / after).ravel())
    prev = None
    for a, b in zip(np.r_[0, cuts], np.r_[cuts, np.inf]):
        key = winners(score(after, d, (a + b) / 2 if np.isfinite(b) else a + 1))
        if key != prev:
            yield round(float(a), 3), key
            prev = key


def main(root, out):
    sed = sediment(root)
    ages = sed[:, :, 4].mean(axis=0)
    print("S1 above then below, n age uncertainty", sed[:, :, [1, 4, 5]].astype(int))
    print("illustrative starts", ages)
    y, x, z = terrain(root)
    models = read(root)[1]
    print("candidate codes", list(enumerate(NAMES)))
    fig, axes = plt.subplots(2, 2, figsize=(10, 6), sharex=True, sharey=True)
    for label in [
        "Reference",
        "Low Caspian",
        "High Caspian",
        "Altitude cost",
        "Below 1500 m",
        "Eight directions",
    ]:
        print(label)
        d = run(y, x, z, **SETTINGS[label])[0][KEEP]
        travel = approach(d, y, x)
        for i, (l, r, (c, _, v)) in models.items():
            _, arr = rates(d, l[0], c, v)
            post = arr[:, 1]
            print("S", i - 38, "post at 100", *np.round(post, 4))
            for j, dist in enumerate(travel):
                print(list(START)[j], "lead switches", list(switches(post, dist)))
                if label != "Reference":
                    continue
                if j < 2:
                    ax = axes[j, i - 62]
                    leads = np.linspace(2, 32, 601)
                    curves = score(post, dist, leads)
                    for n, line, col in zip(
                        NAMES,
                        curves.T,
                        [
                            "#bd4a2d",
                            "#14795c",
                            "#3662a1",
                            "#713778",
                            "#aa7212",
                            "#107f95",
                        ],
                    ):
                        ax.plot(leads + 100, line, label=n, color=col, lw=2)
                    for start in ages if j == 0 else [109.2, 121]:
                        ax.axvline(start, ls=":", color=".45", lw=1)
                    ax.set(
                        title=f"{list(START)[j]}  ·  S{i - 38}",
                        ylim=(2.2, 6),
                        xlim=(102, 132),
                    )
                    ax.spines[["top", "right"]].set_visible(False)
                starts = [ages, [93.7, 109.2, 121], [110, 120, 130]][j]
                for k, t in enumerate((100, 110, 117)):
                    for a in starts:
                        if a <= t:
                            continue
                        values = score(arr[:, k + 1], dist, a - t)
                        print(
                            "start",
                            a,
                            "contact",
                            t,
                            *np.round(values, 3),
                            "winners at half equal double",
                            *(
                                winners(score(arr[:, k + 1], dist, a - t, f))
                                for f in [0.5, 1, 2]
                            ),
                        )
    fig.suptitle(
        "Minimum movement required for a meeting 100,000 years ago", weight="bold"
    )
    fig.supxlabel("Assumed start age (thousands of years ago)", y=0.084, fontsize=11)
    fig.supylabel("Net kilometres per 25 years", fontsize=11)
    fig.legend(
        *axes[0, 0].get_legend_handles_labels(),
        loc="lower center",
        ncol=6,
        frameon=False,
    )
    fig.tight_layout(rect=(0, 0.105, 1, 1))
    fig.savefig(out, dpi=130)


if __name__ == "__main__":
    main(Path(sys.argv[1]), sys.argv[2])

"""Paired track measurements and sensitivity of demographic counts."""

import hashlib
import re
import sys
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pymupdf


def read(root):
    for name, digest in [
        (
            "aba8940_SM.pdf",
            "fd86a56257aad33798250bb7ffbaa386cca61828cd9724a8329ff07300b141c9",
        ),
        (
            "roz84.pdf",
            "1549a9ce9c6339e4b6e518fee75c82a189c73fd9f798cc11ec7e54223e3d0c17",
        ),
        (
            "port84.txt",
            "d2635e98e981302b9454673b19aac9e0a3e84acdd3078a62121203825fd6dee9",
        ),
    ]:
        assert hashlib.sha256((root / name).read_bytes()).hexdigest() == digest
    with pymupdf.open(root / "aba8940_SM.pdf") as doc:
        t = " ".join(doc[39].get_text().split()).split("Table S11.")[1]
        rows = re.findall(r"((?:HPR|PR)\d+) [RL] ((?:[\d.-]+ ){7}[\d.-]+)", t)
        assert len(rows) == 7
        al = {
            k: np.array([float(v.split()[i]) for i in [1, 5, 0]])
            for k, v in rows
            if k != "PR212"
        }
        assert "21.5 (n=22)" in " ".join(doc[40].get_text().split())
    with pymupdf.open(root / "roz84.pdf") as doc:
        age = np.array(
            re.findall(
                r"D3b-\d Frequency (\d+) (\d+) (\d+)",
                " ".join(doc[9].get_text().split()),
            ),
            int,
        )
        counts = np.fromstring(
            " ".join(doc[7].get_text().split()).split("D3b-4 ")[1].split(" D3b-5")[0],
            sep=" ",
        ).reshape(4, 4)
        assert np.array_equal(age.sum(0), [71, 50, 11]) and counts[3, 0] == age[3].sum()
        assert "162.5 cm" in doc[6].get_text() and "6.54" in doc[5].get_text()
    raw = (root / "port84.txt").read_text().split("Footprint #\t")[1].split("\n\n")[0]
    pt = {}
    for line in raw.splitlines()[1:]:
        key, _, l, w, index, *_ = line.split("\t")
        pt[key] = np.array([float(v) / 10 if v != "–" else np.nan for v in [l, w]])
        if index != "–":
            assert abs(pt[key][1] / pt[key][0] - float(index)) <= 0.005
    assert len(pt) == 20
    return al, pt, age, counts


def spread(vals):
    low, high = np.nanmin(vals), np.nanmax(vals)
    return (high - low) / (high + low)


def proportion(q, s, f, y):
    # q fraction labelled adult, s sensitivity, f false positive fraction,
    # y expected surviving prints per nonadult relative to an adult.
    if not 0 <= f <= q <= s <= 1 or s == f or y <= 0:
        raise ValueError
    return y * (q - f) / (s - q + y * (q - f))


def main(root, out):
    al, pt, age, counts = read(root)
    print("Le Rozel D3b-4 length, tarsometatarsal, width, stature", counts)
    print("age rows", age)
    n = age[3].sum()
    print(
        "length and width overlap",
        int(counts[0, 0] + counts[2, 0] - n),
        int(counts[0, 0]),
    )
    print("minimum width-only inputs", int(n - counts[0, 0] - counts[1, 0]))
    a = np.stack(list(al.values()))
    print(
        "Alathar index D2 vs hallux, ratio of means",
        np.round(a[:, 1].mean() / a[:, [0, 2]].mean(0), 5),
    )
    print(
        "Alathar drops HPR003 D2",
        np.delete(a, 2, axis=0)[:, 1].sum() / np.delete(a, 2, axis=0)[:, 0].sum(),
    )
    groups = {"Alathar": a[:, :2]}
    track = np.stack([v for k, v in pt.items() if k[0] in "ABC"])
    for letter in "ABC":
        groups[letter] = np.stack([v for k, v in pt.items() if k.startswith(letter)])
    groups["A–C"] = track
    print(
        "group rows paired | mean length width all | paired means | ratio of means all / paired | mean ratio | min symmetric tolerance length width"
    )
    for name, x in groups.items():
        pairs = x[np.isfinite(x).all(axis=1)]
        m = np.nanmean(x, axis=0)
        l, w = pairs.T
        print(
            name,
            len(x),
            len(l),
            *np.round(
                [
                    *m,
                    l.mean(),
                    w.mean(),
                    m[1] / m[0],
                    w.mean() / l.mean(),
                    (w / l).mean(),
                    spread(x[:, 0]),
                    spread(x[:, 1]),
                ],
                5,
            ),
        )
        print(
            "adult screen length width disagree",
            sum(l * 6.54 >= 162.5),
            sum(w * 6.54 / 0.43 >= 162.5),
            sum((l * 6.54 >= 162.5) != (w * 6.54 / 0.43 >= 162.5)),
        )
        if name in ("Alathar", "A–C"):
            for cut in (150, 155, 160, 162.5, 165, 170, 175):
                print(
                    "screen",
                    cut,
                    "discordant at width ratios .40 .43 .46",
                    *(
                        int(np.sum((l * 6.54 >= cut) != (w * 6.54 / ratio >= cut)))
                        for ratio in (0.4, 0.43, 0.46)
                    ),
                )
    print(
        "trackway means minimum symmetric tolerance lengths and widths",
        *(
            round(spread(np.array([np.nanmean(groups[k][:, i]) for k in "ABC"])), 5)
            for i in [0, 1]
        ),
    )
    print(
        "Portuguese and Arabian paired checks, cm | disparity of implied heights | index"
    )
    for key, v in {**pt, **al}.items():
        l, w = v[:2]
        if np.isfinite(l + w):
            print(key, l, w, round((w / 0.43 - l) * 6.54, 2), round(w / l, 4))
    q = age[3, 2] / n
    print("child majority tipping ratio", age[3, 0] / sum(age[3, 1:]))
    for s, f in [(1, 0), (0.75, 0), (0.5, 0), (0.5, 0.03)]:
        print(
            "s f adult share at yield ratios 1 2 4 and yield for parity",
            s,
            f,
            *np.round(
                [proportion(q, s, f, y) for y in [1, 2, 4]] + [(s - q) / (q - f)], 4
            ),
        )
    fig, (ax, bx) = plt.subplots(1, 2, figsize=(10, 4.6))
    for (name, x), color, marker in zip(
        groups.items(),
        ["#842542", "#217675", "#415594", "#ac610e"],
        ["o", "s", "^", "D"],
        strict=False,
    ):
        ax.scatter(*x.T, color=color, marker=marker, s=46, label=name)
    ax.axhline(0.43 * 162.5 / 6.54, ls=":", color=".45")
    ax.axvline(162.5 / 6.54, ls=":", color=".45")
    ax.set(
        title="Same length, different width",
        xlabel="Track length (cm)",
        ylabel="Forefoot width (cm)",
        xlim=(24, 30),
        ylim=(8, 14.4),
    )
    ax.legend(loc="upper left", ncol=2, frameon=False)
    grid = np.linspace(0.5, 12, 200)
    for s, col in [(1, "#217675"), (0.75, "#415594"), (0.5, "#ac610e")]:
        bx.plot(
            grid,
            [100 * proportion(q, s, 0, y) for y in grid],
            label=f"{s:.0%} adult detection",
            color=col,
            lw=2,
        )
    bx.axhline(50, ls=":", color=".45")
    bx.set(
        title="Who left the Le Rozel tracks?",
        xlabel="Surviving prints per nonadult relative to an adult",
        ylabel="Implied adult share of people (%)",
        ylim=(0, 80),
        xlim=(0.5, 12),
    )
    bx.legend(frameon=False, loc="lower right")
    for p in (ax, bx):
        p.spines[["right", "top"]].set_visible(False)
    fig.tight_layout()
    fig.savefig(out, dpi=130)


if __name__ == "__main__":
    main(Path(sys.argv[1]), sys.argv[2])

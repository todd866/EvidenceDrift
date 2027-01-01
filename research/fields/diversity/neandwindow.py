"""Denisova Cave age uncertainty and the information in a long-tract count."""

import hashlib, re, sys
from pathlib import Path
import numpy as np
from scipy.special import gammaln
import pymupdf


def read(root):
    for name, digest in [
        (
            "PMC13037865.1.txt",
            "bf36885faba9e1110595957b0742cfdc20135027f6647ea77ce8ae9dee35ce20",
        ),
        (
            "pnas.2534576123.sapp.pdf",
            "df745d721cd559d043a9ce1aca8576ee072b7078fe5e9deb46d46b1d015d0640",
        ),
    ]:
        assert hashlib.sha256((root / name).read_bytes()).hexdigest() == digest
    body = (root / "PMC13037865.1.txt").read_text()
    ages = {}
    for line in body.splitlines():
        bits = line.split("\t")
        if len(bits) > 7 and bits[1] in ["D5", "D17"]:
            age, two = map(
                int, re.fullmatch(r"(\d+) ka ± (\d+) ka \(2 SD\)", bits[5]).groups()
            )
            ages[bits[1]] = (age, two / 2)
    assert len(ages) == 2
    with pymupdf.open(root / "pnas.2534576123.sapp.pdf") as doc:
        page = " ".join(doc[89].get_text().split())
    a, b = page.split("Table S33.")
    overall = re.findall(r"Neandertal (D\d+) (AA_map|deCODE) (0\.\d+)", a)
    calls = re.findall(
        r"Neandertal (D\d+) (0\.\d+) (AA_map|deCODE) AFR (\d+) (\d+\.\d+)", b
    )
    assert len(overall) == 4 and len(calls) == 8
    for name in ages:
        f = [float(v) * 100 for k, _, v in overall if k == name]
        print(
            name,
            "age SD",
            *ages[name],
            "overall AFR % range",
            round(min(f), 2),
            round(max(f), 2),
        )
        for p in ["0.25", "0.4"]:
            rows = [
                (int(n), float(v))
                for k, pen, _, n, v in calls
                if k == name and pen == p
            ]
            assert len(rows) == 2
            print(
                name,
                p,
                "counts AA/deCODE",
                *[n for n, _ in rows],
                "total excess cM above 0.2",
                *[round(n * (v - 0.2), 3) if n else 0 for n, v in rows],
            )
    # Fig S47 longest bar labels, read visually in cM. No assumption of the map used.
    for key, peak in [("D17", 0.480), ("D5", 0.595)]:
        print(
            key,
            "Fig S47 maximum",
            peak,
            "possible S33 rows with at least five calls and this maximum",
        )
        for k, pen, mapname, n, v in calls:
            if k == key and int(n) >= 5:
                bound = 0.2 + int(n) * (float(v) + 0.005 - 0.2)
                print(
                    pen,
                    mapname,
                    "max length bound",
                    round(bound, 4),
                    "compatible with peak upper-bound check",
                    peak <= bound,
                )
    return ages


def tail(t, age, cut=0.002, chrom=44):
    g = 40 * (t - age)
    # Equal-sized chromosomes. Starts at the left boundary or after a breakpoint.
    return np.where(
        g > 0, (chrom + (60 - chrom * cut) * g) * np.exp(-np.maximum(g, 0) * cut), 0.0
    )


def curves(age, share=1, eff=1, cut=0.002, chrom=44, pulse=109):
    age = np.asarray(age, dtype=float)
    base = 0.05 * tail(200, age, cut, chrom)
    start = np.clip(age, 100, 120)
    u = 40 * (start - age)
    v = 40 * (120 - age)

    def primitive(g):
        return -(chrom + (60 - chrom * cut) * (g + 1 / cut)) * np.exp(-g * cut) / cut

    continuous = (primitive(v) - primitive(u)) / 800
    t = 10 / np.sqrt(3)
    bursts = (tail(110 - t, age, cut, chrom) + tail(110 + t, age, cut, chrom)) / 2
    return eff * (
        base
        + share * 0.005 * np.array([continuous, bursts, tail(pulse, age, cut, chrom)])
    )


def pmf(mu):
    k = np.arange(int(mu.max() + 15 * np.sqrt(mu.max()) + 100))
    p = np.exp(-mu[..., None] + k * np.log(mu[..., None]) - gammaln(k + 1))
    assert np.max(abs(p.sum(-1) - 1)) < 1.0e-10
    return p


def compare(center, sd, share=1, eff=1, step=0.02, cut=0.002, chrom=44, pulse=109):
    if sd:
        a = center + np.arange(-6 * sd + step / 2, 6 * sd, step)
        w = np.exp(-0.5 * ((a - center) / sd) ** 2)
        w /= w.sum()
    else:
        a, w = np.array([center]), np.ones(1)
    mu = curves(a, share, eff, cut, chrom, pulse)
    p = pmf(mu)
    pooled = np.einsum("ijk,j->ik", p, w)
    unknown = 0.5 + 0.25 * np.abs(pooled[0] - pooled[1:]).sum(-1)
    known = 0.5 + 0.25 * np.abs(p[0] - p[1:]).sum(-1) @ w
    return mu @ w, unknown, known


def joint(center, sd, pulse, eff=1, share=1, step=0.02):
    # Both bins come from the same uncertain sample date.
    if sd:
        a = center + np.arange(-6 * sd + step / 2, 6 * sd, step)
        w = np.exp(-0.5 * ((a - center) / sd) ** 2)
        w /= w.sum()
    else:
        a, w = np.array([center]), np.ones(1)
    args = dict(pulse=pulse, eff=eff, share=share)
    total = curves(a, **args)
    high = curves(a, cut=0.006, **args)
    short = pmf(total - high)
    long = pmf(high)
    prob = np.array([(s.T * w) @ l for s, l in zip(short, long)])
    return (
        0.5 + 0.25 * np.abs(prob[0] - prob[1:]).sum((1, 2)),
        high @ w,
        np.exp(-high) @ w,
    )


def main(root, out):
    ages = read(root)
    print(
        "age, SD, exposure, retention, expected counts steady/two/one, accuracy marginal two/one, known two/one"
    )
    for center, sd in [*ages.values(), (110, 1), (110, 0), (118, 0), (80, 0), (52, 0)]:
        for share, eff in (
            [(1, 1), (0.25, 1), (1, 0.25), (0, 1)] if sd == 5 else [(1, 1)]
        ):
            mu, u, k = compare(center, sd, share, eff)
            print(center, sd, share, eff, *mu.round(3), *u.round(5), *k.round(5))
    for step, cut, chrom in [
        (0.005, 0.002, 44),
        (0.02, 0.002, 0),
        (0.02, 0.004, 44),
        (0.02, 0.001, 44),
    ]:
        print(
            "D17 step, cut M, chromosomes, accuracy two/one",
            step,
            cut,
            chrom,
            *compare(*ages["D17"], step=step, cut=cut, chrom=chrom)[1].round(5),
        )
    for center, sd in [(110, 0), (110, 5), (118, 5)]:
        grid = np.linspace(100, 120, 201)
        scores = np.array(
            [compare(center, sd, step=0.1, pulse=date)[1][1] for date in grid]
        )
        j = scores.argmin()
        print(
            "single pulse sweep age SD best date, accuracy finer integration",
            center,
            sd,
            grid[j],
            round(compare(center, sd, pulse=grid[j])[1][1], 5),
        )
    print(
        "two bins: age SD, pulse ka, retention, exposure, accuracy two/one, expected >=0.6 cM steady/two/one"
    )
    for center, sd, date in [(110, 0, 111.7), (110, 5, 112.0), (118, 5, 114.9)]:
        for eff, share in [(1, 1), (0.25, 1), (1, 0.25)]:
            v, h, zero = joint(center, sd, date, eff, share)
            print(center, sd, date, eff, share, *v.round(5), *h.round(3))
            print("probability of zero >=0.6 cM", *zero.round(6))
    plot(ages, out)


def plot(ages, out):
    import matplotlib.pyplot as plt

    fig, (a, b) = plt.subplots(2, 1, figsize=(9, 6), layout="constrained", sharex=True)
    age = np.linspace(90, 130, 1601)
    mu = curves(age)
    p = pmf(mu)
    for i, (name, col) in enumerate(
        zip(
            ["Steady 120–100 ka", "Two bursts", "One burst at 109 ka"],
            ["#182d45", "#b24720", "#13776b"],
        )
    ):
        a.plot(age, mu[i], color=col, label=name, lw=2)
        if i:
            b.plot(
                age,
                50 + 25 * np.abs(p[0] - p[i]).sum(-1),
                color=col,
                lw=2,
                label=name + " vs steady",
            )
    for ax in [a, b]:
        ax.axvspan(100, 120, color="#e8f2f1", zorder=-1)
        for label, (c, sd) in ages.items():
            ax.axvline(c, ls=":", color="#526575")
        ax.spines[["right", "top"]].set_visible(False)
        ax.legend(loc="upper left", fontsize=8, frameon=False)
    for label, (c, sd) in ages.items():
        a.text(c, 1.02, label, transform=a.get_xaxis_transform(), ha="center")
    a.set(ylabel="Expected count ≥0.2 cM", ylim=(0, 82))
    b.set(
        xlabel="Age of hypothetical genome (thousand years ago)",
        ylabel="Optimal accuracy (%)",
        xlim=(130, 90),
        ylim=(48, 103),
    )
    fig.savefig(out, dpi=150)


if __name__ == "__main__":
    main(Path(sys.argv[1]), sys.argv[2])

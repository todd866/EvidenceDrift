"""Upper-tail check of single-probability match simulations in NEANDMIX."""

import sys, hashlib
from pathlib import Path
import numpy as np
from scipy.special import betainc, ndtr
from scipy.stats import binom
import pymupdf
from neandmix import model, simulate, read


def plot(pdf):
    assert (
        hashlib.sha256(pdf.read_bytes()).hexdigest()
        == "affbaff4959eb385dd97bfb1a5da7a65348ede6aed47d51ebad2a304caa3a8d6"
    )
    with pymupdf.open(pdf) as doc:
        (ref,) = doc[5].get_images()
        assert ref[2:4] == (1570, 2048)
        im = pymupdf.Pixmap(doc, ref[0])

        def top(x):
            return min(y for y in range(1036, 1151) if min(im.pixel(x, y)) < 170)

        ticks = [y for y in range(1036, 1151) if min(im.pixel(1007, y)) < 170]
        assert ticks[::2] == [1057, 1088, 1119, 1150]
        heights = [1150 - top(i) for i in range(1212, 1218)]
        print("final columns", heights, "vertical pixels per unit", (1150 - 1057) / 7.5)
        red = [1200, 1203, 1209]
        assert all(im.pixel(x, 1145)[0] - im.pixel(x, 1145)[1] > 45 for x in red)
        print("red bar heights", [1150 - top(x) for x in red])
        return heights


def smooth(mean, sd, low, high):
    # Beta variances p(1-p)/n before truncation, nearest 0.001 after.
    x = np.arange(300, 1001) / 1000
    edges = np.r_[0.3, x[:-1] + 0.0005, 1.0]

    def probs(p, n):
        c = betainc(p * (n - 1), (1 - p) * (n - 1), edges)
        return np.diff(c) / (1 - c[0])

    left, right = mean - 0.05, mean
    for _ in range(48):
        p = (left + right) / 2
        a, b = probs(p, low), probs(p, high)
        sq = (x - mean) ** 2
        f = (sd**2 - b @ sq) / ((a - b) @ sq)
        w = f * a + (1 - f) * b
        if w @ x < mean:
            left = p
        else:
            right = p
    assert 0 <= f <= 1 and abs(w @ x - mean) < 1e-10
    return x, w, p, f


def run(root):
    plot(root / "iasi58.pdf")
    rng = np.random.default_rng(57241)
    print(
        "family method n low high p fraction expected_ge_98 ge_99 perfect prob_le_3_perfect joint joint_le3_perfect joint_le3_ge99 joint_le3_ge98 capped_joint expected_band band6 band9 band6_narrow bounded strict"
    )
    fits = read(root / "iasimedia-2.xlsx")[0]
    for family, fn in [("discrete", model), ("smooth", smooth), ("fitted", None)]:
        for r in fits:
            if r[0] != "EarlyOoA":
                continue
            if family != "discrete" and r[1] == "Shotgun":
                continue
            n = int(r[13])
            m, s = r[2:4]
            k = int(m * (1 - m) / s**2)
            pairs = (
                [(k, k + 1), (15, 80), (10, 60), (6, 60), (4, 120)] if fn else [(0, 0)]
            )
            for low, high in pairs:
                if fn:
                    x, w, p, f = fn(m, s, low, high)
                else:
                    x = np.arange(300, 1001) / 1000
                    edges = np.r_[0.3, x[:-1] + 0.0005, 1.0]
                    a, b, s, t, f = r[5:10]
                    w = np.diff(
                        f * ndtr((edges - a) / s) + (1 - f) * ndtr((edges - b) / t)
                    )
                    w /= w.sum()
                    p = float("nan")
                counts = rng.multinomial(n, w, size=2000)
                if r[1] == "Shotgun":
                    continue
                gain, weight, a, b, it = simulate(x, counts)[0].T
                joint = (
                    (gain * n >= r[11]) & (weight >= r[9]) & ((b - a) >= r[6] - r[5])
                )
                tails = [counts[:, x >= v].sum(axis=1) for v in (1, 0.99, 0.98)]
                prob = w[x == 1].sum()
                band = (x >= 0.895) & (x < 0.97)
                shoulder = counts[:, band].sum(axis=1)
                narrow = counts[:, (x >= 0.90) & (x < 0.965)].sum(axis=1)
                eligible = joint & (tails[2] <= 3)
                print(
                    family,
                    r[1],
                    n,
                    low,
                    high,
                    round(p, 6),
                    round(f, 6),
                    *(round(n * w[x >= v].sum(), 3) for v in (0.98, 0.99, 1)),
                    f"{binom.cdf(3, n, prob):.5g}",
                    joint.sum(),
                    *((joint & (tail <= 3)).sum() for tail in tails),
                    (joint & (it == 1000)).sum(),
                    round(n * w[band].sum(), 3),
                    (eligible & (shoulder >= 6)).sum(),
                    (eligible & (shoulder >= 9)).sum(),
                    (eligible & (narrow >= 6)).sum(),
                    (eligible & (shoulder >= 6) & (shoulder <= 23)).sum(),
                    (
                        joint & (tails[2] <= 1) & (shoulder >= 9) & (shoulder <= 18)
                    ).sum(),
                    flush=True,
                )


if __name__ == "__main__":
    run(Path(sys.argv[1]))

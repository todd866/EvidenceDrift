"""Sensitivity model for selection exposure. Published aggregate targets only."""

import sys
from hashlib import sha256
from pathlib import Path

import numpy as np
import pymupdf

N = 6000
BASE = 48670
END = (51267, 405050)
BINS = ((0.24, 0.515), (0.013, 0.188))
RATES = (5.48 / (4 * END[0]), 1.19e-4 / (4 * END[0]))


def verify(path):
    assert (
        sha256(path.read_bytes()).hexdigest()
        == "0f458f3c1cf2cfc5f1d736dc2e11f2a16ca392c1c0959bb8ccf87531820a2164"
    )
    with pymupdf.open(path) as doc:
        for i, parts in [
            (8, ["The SNP rs3008049", "37.1%", "6.7%", "s = 0.005", "15.4 kya"]),
            (16, ["48670", "51267 and 405050", "5.48, 1.19e-4", "16.1 kya"]),
            (20, ["1000 trajectories", "0.371 [0.24–0.515]", "0.067 [0.013–0.188]"]),
        ]:
            s = " ".join(doc[i].get_text().split())
            assert all(v in s for v in parts)


def update(p, q, s, fixed=False):
    # Genotypes with k copies have weights 1+k*s during exposure.
    if fixed:
        return p + q * s * p * (1 - p) / (1 + 2 * s * p)
    return p + (q * s) * p * (1 - p) / (1 + 2 * (q * s) * p)


def sizes(g, steps):
    return tuple(round(BASE * (final / BASE) ** (g / steps)) for final in END)


def simulate(
    f, q, s, active=616, fixed=False, flow=1, founders=None, seed=610, steps=616
):
    rng = np.random.default_rng(seed)
    a = np.full(N, f, dtype=float)
    b = a.copy()
    if founders:
        a = rng.binomial(2 * founders, a) / (2 * founders)
    ab, ba = [r * flow for r in RATES]
    for g in range(1, steps + 1):
        if g > steps - active:
            a = update(a, q, s, fixed)
        a, b = (1 - ba) * a + ba * b, (1 - ab) * b + ab * a
        na, nb = sizes(g, steps)
        a = rng.binomial(2 * na, a) / (2 * na)
        b = rng.binomial(2 * nb, b) / (2 * nb)
    return a, b


def counts(a, b):
    (l, h), (u, v) = BINS
    first = (l <= a) & (a <= h)
    second = (u <= b) & (b <= v)
    close = (abs(a - 0.371) <= 0.025) & (abs(b - 0.067) <= 0.01)
    return first.sum(), second.sum(), (first & second).sum(), close.sum()


def report():
    print("replicates", N, "seed base 610")
    print("scenario f A_q05 median q95 B_median A_hits B_hits both_hits narrow_hits")
    for i, f in enumerate((0.02, 0.03)):
        reference = None
        for label, q, s, kwargs in [
            ("neutral", 1, 0, {}),
            ("broad", 1, 0.005, {}),
            ("tenthSame", 0.1, 0.005, {}),
            ("tenthStrong", 0.1, 0.05, {}),
            ("tenthQuota", 0.1, 0.05, {"fixed": True}),
            ("late", 1, 0.02, {"active": 154}),
            ("noFlow", 1, 0.005, {"flow": 0}),
            ("flow10", 1, 0.005, {"flow": 10}),
            ("flow20", 1, 0.005, {"flow": 20}),
            ("halfSlope", 1, 0.0025, {}),
            ("olderSplit", 1, 0.005, {"steps": 644}),
            ("founderNeutral", 1, 0, {"founders": 5}),
            ("founderBroad", 1, 0.005, {"founders": 50}),
        ]:
            a, b = simulate(f, q, s, seed=610 + i, **kwargs)
            if label == "broad":
                reference = (a, b)
            if label == "tenthStrong":
                assert all(np.array_equal(x, y) for x, y in zip(reference, (a, b)))
            print(
                label,
                f,
                *(
                    f"{x:.5f}"
                    for x in (*np.quantile(a, [0.05, 0.5, 0.95]), np.median(b))
                ),
                *counts(a, b),
                flush=True,
            )
    print("zero in 1000, one-sided 95% upper", f"{1 - 0.05**0.001:.6f}")


if __name__ == "__main__":
    verify(Path(sys.argv[1]))
    report()

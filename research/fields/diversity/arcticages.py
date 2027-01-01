"""Recompute selection ranks and sensitivity from Stæger et al., ST7 and ST9."""

from hashlib import sha256
from itertools import product
from pathlib import Path
import sys
import numpy as np
from openpyxl import load_workbook
from scipy.stats import betabinom, binomtest, false_discovery_control

DIGEST = "66856800db6006932f268b5095fe5b6bce1b7d1b4baf3b09af0a465cf2520ce8"


def read(path):
    assert sha256(Path(path).read_bytes()).hexdigest() == DIGEST
    book = load_workbook(path, read_only=True, data_only=True)
    age = {r[0]: r for r in list(book["ST7"].values)[2:] if r[0]}
    tests = list(book["ST9"].values)[1:]
    book.close()
    assert len(tests) == 5 and all(r[6] == 1000 for r in tests)
    assert [r[0] for r in tests][:2] == ["FADS1/2", "CPT1A"]
    return age, tests


def audit(tests):
    n = np.array([int(r[5]) - 1 for r in tests])
    p = (n + 1) / 1000
    q = false_discovery_control(p)
    ci = np.array([binomtest(k, 999).proportion_ci() for k in n])
    assert np.allclose(p, [r[7] for r in tests])
    assert np.allclose(q, [r[10] for r in tests], rtol=0, atol=5e-9)
    assert np.allclose(ci, [r[8:10] for r in tests], rtol=0, atol=1e-10)
    return n, p, q, ci


def cdfs(n, prior, size):
    # BH at 5% for five candidates gives thresholds .01 ... .05.
    # A rank includes the focal variant, so ties at the cutoff pass.
    assert size % 100 == 0
    cut = np.arange(1, 6) * (size // 100) - 1
    return betabinom.cdf(cut, size - 1, n[:, None] + prior, 999 - n[:, None] + prior)


def independent(cdf):
    # Sum all 6^5 possible threshold bins. Bin 6 never clears a cutoff.
    mass = np.diff(cdf, axis=1, prepend=0.0, append=1.0)
    assert mass.min() > -1e-9
    mass = np.maximum(0, mass)
    bins = np.array(list(product(range(1, 7), repeat=5)))
    prob = np.prod(mass[np.arange(5), bins - 1], axis=1)
    assert abs(prob.sum() - 1) < 1e-8
    ranks = np.arange(1, 6)
    passing = np.max((np.sort(bins, axis=1) <= ranks) * ranks, axis=1)
    return prob @ (bins <= passing[:, None])


def envelope(cdf):
    # FADS passes whenever it and CPT1A both reach .02.
    # At .03 at least one of the other three must reach .03.
    # At .04 or .05 at least one of LDLR and SI must reach .05.
    lo = max(cdf[0, 0], cdf[0, 1] + cdf[1, 1] - 1)
    hi = min(cdf[0, 4], cdf[0, 1] + cdf[4, 2] + cdf[2:4, 4].sum())
    return lo, hi


def main(path):
    ages, tests = read(path)
    for name in ("FADS1/2", "CPT1A"):
        r = ages[name]
        print(
            name,
            r[1],
            int(r[4]),
            r[5],
            "Greenland Inuit, Indigenous Mexican",
            r[16],
            r[9],
        )
    n, p, q, ci = audit(tests)
    print("exceedances p BH and BH at lower and upper marginal limits")
    low, high = false_discovery_control(ci, axis=0).T
    for i, r in enumerate(tests):
        print(r[0], n[i], *(f"{v[i]:.6f}" for v in (p, q, low, high)))
    print(
        "symmetric prior, panel incl. target, independent FADS CPT1A, FADS dependence bounds"
    )
    for prior in (0.5, 1.0):
        for size in (500, 1000, 2000, 5000):
            c = cdfs(n, prior, size)
            print(
                prior, size, *(f"{v:.6f}" for v in (*independent(c)[:2], *envelope(c)))
            )


if __name__ == "__main__":
    main(sys.argv[1])

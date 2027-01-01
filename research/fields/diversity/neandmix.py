"""One match probability, varying effective marker counts. No individual data."""

from math import comb, exp, log, sqrt
from pathlib import Path
import sys
import numpy as np
from numba import njit, prange
from neandearly import read


def atoms(n, p):
    k = np.arange((3 * n + 9) // 10, n + 1)
    mass = np.array([comb(n, int(i)) * p ** int(i) * (1 - p) ** int(n - i) for i in k])
    return k / n, mass / mass.sum()


def model(mean, sd, low, high):
    # Solve both conditional moments after the three-tenths cutoff.
    def mix(p):
        a, b = atoms(low, p)
        c, d = atoms(high, p)
        u = b @ ((a - mean) ** 2)
        v = d @ ((c - mean) ** 2)
        f = (sd**2 - v) / (u - v)
        return np.r_[a, c], np.r_[f * b, (1 - f) * d], f

    l, r = mean - 0.05, mean
    for _ in range(52):
        p = (l + r) / 2
        x, w, f = mix(p)
        if x @ w < mean:
            l = p
        else:
            r = p
    assert 0 <= f <= 1 and abs(x @ w - mean) < 1e-10
    return x, w, p, f


@njit
def fit(x, mass, pooled):
    m = (mass * x).sum()
    v = (mass * (x - m) ** 2).sum()
    a, b, s, w = 0.3, 0.7, 0.1, 0.5
    for it in range(1000):
        u = y = z = 0.0
        for j in range(len(x)):
            q = mass[j] / (
                1
                + (1 - w)
                / w
                * exp(min(650.0, (b - a) * (x[j] - (a + b) / 2) / (s * s)))
            )
            u += q
            y += q * x[j]
            z += q * x[j] * x[j]
        if min(u, 1 - u) < 1e-13:
            return 0.0, 0.0, 0.0, 0.0, float(it + 1)
        lo = y / u
        hi = (m - y) / (1 - u)
        if pooled:
            var = v - u * (1 - u) * (hi - lo) ** 2
        else:
            var = (m * m + v - z) / (1 - u) - hi * hi
        if var < 1e-14:
            return 0.0, 0.0, 0.0, 0.0, -1.0
        change = max(abs(lo - a), abs(hi - b), abs(sqrt(var) - s), abs(u - w))
        a, b, s, w = lo, hi, sqrt(var), u
        if change < 1e-8:
            break
    gain = 1 + log(v / (s * s))
    for j in range(len(x)):
        y = log(w) - 0.5 * ((x[j] - a) / s) ** 2
        z = log(1 - w) - 0.5 * ((x[j] - b) / s) ** 2
        gain += 2 * mass[j] * (max(y, z) + log(1 + exp(-abs(y - z))))
    return gain, w, a, b, float(it + 1)


@njit(parallel=True)
def simulate(x, counts):
    out = np.empty((2, len(counts), 5))
    for i in prange(len(counts)):
        use = counts[i] > 0
        freq = counts[i][use] / counts[i].sum()
        for k in range(2):
            out[k, i, :] = fit(x[use], freq, k == 1)
    return out


if __name__ == "__main__":
    rng = np.random.default_rng(57241)
    print(
        "method n low high p fraction_low algorithm LR_ge joint_ge negative capped degenerate capped_hits out_of_2000 expected_perfect"
    )
    for r in read(Path(sys.argv[1]))[0]:
        if r[0] != "EarlyOoA":
            continue
        n = int(r[13])
        m, s = r[2:4]
        k = int(m * (1 - m) / s**2)
        for low, high in [(k, k + 1), (15, 80), (10, 60), (6, 60), (4, 120)]:
            x, w, p, f = model(m, s, low, high)
            counts = rng.multinomial(n, w, size=2000)
            for name, res in zip(["upper", "pooled"], simulate(x, counts)):
                gain, weight, a, b, it = res.T
                hit = gain * n >= r[11]
                joint = hit & (weight >= r[9]) & ((b - a) >= r[6] - r[5])
                print(
                    r[1],
                    n,
                    low,
                    high,
                    round(p, 6),
                    round(f, 6),
                    name,
                    hit.sum(),
                    joint.sum(),
                    (gain * n < -0.001).sum(),
                    (it == 1000).sum(),
                    (it < 0).sum(),
                    (hit & (it == 1000)).sum(),
                    round(n * w[x == 1].sum(), 2),
                    flush=True,
                )

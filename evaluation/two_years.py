"""Which model reproduces these printed forest plots?

Figure 2 and the first panel of Figure 3, DOI 10.1002/jmv.28852.
Inferred event counts describe compatible input rows only. The procedure
does not recover actual participant counts, software settings or study overlap.
"""

from functools import lru_cache
from math import ceil, exp, floor, fsum, log, sqrt
from statistics import NormalDist

Z = NormalDist().inv_cdf(0.975)
HALF_UNIT = 0.0005 + 1e-12

# Each panel ends with its published pooled row. Columns are rate, limits and Z.
PANELS = {
    "any": (
        (0.633, 0.596, 0.669, 6.802),
        (0.382, 0.312, 0.458, -3.039),
        (0.765, 0.514, 0.909, 2.061),
        (0.550, 0.521, 0.578, 3.415),
        (0.368, 0.296, 0.446, -3.253),
        (0.231, 0.174, 0.300, -6.663),
        (0.378, 0.249, 0.526, -1.623),
        (0.158, 0.052, 0.392, -2.661),
        (0.200, 0.183, 0.219, -23.934),
        (0.628, 0.571, 0.682, 4.311),
        (0.417, 0.401, 0.432, -10.327),
    ),
    "work": (
        (0.113, 0.088, 0.144, -14.494),
        (0.356, 0.231, 0.504, -1.910),
        (0.141, 0.113, 0.175, -13.981),
    ),
    "dyspnoea": (
        (0.438, 0.225, 0.676, -0.499),
        (0.039, 0.027, 0.057, -16.029),
        (0.035, 0.016, 0.076, -7.959),
        (0.133, 0.090, 0.192, -8.374),
        (0.333, 0.212, 0.482, -2.192),
        (0.020, 0.014, 0.027, -23.483),
        (0.134, 0.098, 0.181, -10.268),
        (0.101, 0.043, 0.219, -4.669),
    ),
}


def logit_row(x, n):
    if not 0 < x < n:
        raise ValueError("need both events and non-events")
    return log(x / (n - x)), 1 / x + 1 / (n - x)


def report(theta, variance):
    se = sqrt(variance)
    return (
        *(1 / (1 + exp(-z)) for z in (theta, theta - Z * se, theta + Z * se)),
        theta / se,
    )


def compatible(actual, displayed):
    # Keep either side of a rounding tie.
    return len(actual) == len(displayed) == 4 and all(
        abs(a - b) <= HALF_UNIT for a, b in zip(actual, displayed, strict=True)
    )


@lru_cache(maxsize=256)
def inputs(row, cap=5000):
    p, lo, hi, z = row
    if not 0 <= lo <= p <= hi <= 1:
        raise ValueError("invalid interval")
    choices = []
    for n in range(2, cap + 1):
        for x in range(
            max(1, ceil(n * (p - HALF_UNIT))),
            min(n - 1, floor(n * (p + HALF_UNIT))) + 1,
        ):
            theta, v = logit_row(x, n)
            if abs(theta / sqrt(v) - z) <= HALF_UNIT and compatible(
                report(theta, v), row
            ):
                choices.append((x, n))
    return tuple(choices)


def fit(counts):
    if len(counts) < 2:
        raise ValueError("two or more study rows required")
    rows = [logit_row(x, n) for x, n in counts]

    def pool(tau2):
        weights = [1 / (v + tau2) for _, v in rows]
        precision = fsum(weights)
        theta = fsum(w * t for w, (t, _) in zip(weights, rows, strict=True)) / precision
        return theta, 1 / precision

    mean, v = pool(0)
    q = fsum((t - mean) ** 2 / var for t, var in rows)
    df = len(rows) - 1
    c = 1 / v - v * fsum(1 / var**2 for _, var in rows)
    tau2 = max(0, (q - df) / c)
    return {
        "common": report(mean, v),
        "dl": report(*pool(tau2)),
        "tau2": tau2,
        "q": q,
        "i2": 100 * max(0, 1 - df / q) if q else 0,
    }


def replay(panel, cap=5000):
    *studies, summary = panel
    choices = [inputs(row, cap) for row in studies]
    if any(len(c) != 1 for c in choices):
        raise ValueError(f"unresolved inputs {[len(c) for c in choices]}")
    counts = [c[0] for c in choices]
    results = fit(counts)
    matches = [
        method for method in ("common", "dl") if compatible(results[method], summary)
    ]
    return dict(counts=counts, matches=matches, **results)


if __name__ == "__main__":
    for name, panel in PANELS.items():
        print(name, replay(panel))

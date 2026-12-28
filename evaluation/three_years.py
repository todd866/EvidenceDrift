"""Reconstruct two printed forest plots from aggregate counts, without external libraries.

The candidate model is a binomial likelihood per study with study logits
drawn from a normal distribution. Fit by maximum marginal likelihood.
This implementation is for these small, heterogeneous, interior cases.
It does not fit zero heterogeneity, handle endpoints or select a model.
"""

import math

PANEL_A = ((182, 1594), (23, 407), (33, 111), (728, 1358))
PANEL_B = ((145, 644), (56, 111))
TABLE_ROW = (4, 70)


def logistic(x):
    e = math.exp(-abs(x))
    return (1 if x >= 0 else e) / (1 + e)


def moment(y, n, mu, s, steps):
    """Posterior moments of the standardized random intercept by Simpson quadrature."""
    raw = math.log(y / (n - y))
    lo, hi = sorted((raw, mu))
    for _ in range(50):
        center = (lo + hi) / 2
        if y - n * logistic(center) > (center - mu) / (s * s):
            lo = center
        else:
            hi = center
    p = logistic(center)
    scale = 1 / math.sqrt(n * p * (1 - p) + 1 / (s * s))

    def kernel(x):
        return (
            y * x
            - n * (max(x, 0) + math.log1p(math.exp(-abs(x))))
            - 0.5 * ((x - mu) / s) ** 2
        )

    peak = kernel(center)
    # Concavity places the posterior mode between the raw and pooled logits.
    span = 8
    while max(kernel(center + span * scale), kernel(center - span * scale)) > peak - 50:
        span *= 2
    acc = [0.0] * 5
    for i in range(steps + 1):
        x = center + (2 * i / steps - 1) * span * scale
        t = (x - mu) / s
        weight = 1 if i == 0 or i == steps else 2 if i % 2 == 0 else 4
        q = weight * math.exp(kernel(x) - peak)
        for order in range(5):
            acc[order] += q
            q *= t
    return [a / acc[0] for a in acc[1:]]


def fit(rows, steps=384):
    """Solve the score equations in mean and log SD. Use observed information."""
    if len(rows) < 2 or any(not 0 < y < n for y, n in rows) or steps % 2 or steps < 128:
        raise ValueError(
            "expected at least two interior proportions and even resolution >= 128"
        )
    initial = [math.log(y / (n - y)) for y, n in rows]
    mu = sum(initial) / len(rows)
    sd = math.sqrt(sum((x - mu) ** 2 for x in initial) / len(rows))
    if sd < 1e-6:
        raise ValueError("no variation in logits")
    for _ in range(30):
        u = v = a = b = c = 0.0
        for y, n in rows:
            z, zz, z3, z4 = moment(y, n, mu, sd, steps)
            u += z / sd
            v += zz - 1
            # Negative expected conditional Hessian minus conditional score covariance.
            a += (1 - zz + z * z) / sd**2
            b += (2 * z - z3 + z * zz) / sd
            c += 2 * zz - z4 + zz * zz
        det = a * c - b * b
        if a <= 0 or det <= 0:
            raise ArithmeticError("not at an interior fit")
        if max(abs(u), abs(v)) < 1e-9:
            width = 1.959963984540054 * math.sqrt(c / det)
            return {
                "estimate": logistic(mu),
                "lower": logistic(mu - width),
                "upper": logistic(mu + width),
                "variance": sd**2,
            }
        mu += (c * u - b * v) / det
        sd *= math.exp((a * v - b * u) / det)
    raise ArithmeticError("score did not converge")


def sensitivity():
    return {
        "as_plotted": fit(PANEL_A),
        "comparison_panel": fit(PANEL_B),
        "omit_each": [fit(PANEL_A[:i] + PANEL_A[i + 1 :]) for i in range(4)],
        "table_instead": fit((PANEL_A[0], TABLE_ROW, *PANEL_A[2:])),
        "raw_total": [sum(row[j] for row in PANEL_A) for j in (0, 1)],
        "raw_after_omission": [
            sum(row[j] for i, row in enumerate(PANEL_A) if i != 1) for j in (0, 1)
        ],
    }


if __name__ == "__main__":
    import json

    print(json.dumps(sensitivity(), indent=2))

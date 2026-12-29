"""DerSimonian–Laird pooling of (estimate, within-study variance) pairs."""

from math import erfc, isfinite, sqrt
from statistics import NormalDist


def pool(rows):
    if len(rows) < 2 or any(
        not isfinite(g) or not isfinite(v) or v <= 0 for g, v in rows
    ):
        raise ValueError("insufficient contrasts")

    def fit(tau2):
        w = [1 / (v + tau2) for _, v in rows]
        return w, sum(a * b for a, (b, _) in zip(w, rows)) / sum(w)

    w, m = fit(0)
    q = sum(a * (b - m) ** 2 for a, (b, _) in zip(w, rows))
    df = len(w) - 1
    tau = max(0, (q - df) / (sum(w) - sum(a * a for a in w) / sum(w)))
    w, m = fit(tau)
    z = NormalDist().inv_cdf(0.975) / sqrt(sum(w))
    return {
        "k": len(w),
        "estimate": m,
        "lo": m - z,
        "hi": m + z,
        "p": erfc(abs(m) * sqrt(sum(w) / 2)),
        "Q": q,
        "I2": max(0, 1 - df / q) if q else 0,
        "tau2": tau,
    }

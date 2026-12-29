"""Independent refits from the event totals in two published forest plots."""

from math import erfc, exp, log, sqrt

# Treatment events, total, comparison events, total in plot order.
MACE = [(28, 79, 14, 40), (40, 314, 68, 313), (46, 295, 178, 590), (145, 764, 159, 778)]
NAILS = [
    (148, 414, 28, 47),
    (35, 97, 133, 335),
    (86, 221, 38, 70),
    (37, 128, 128, 292),
    (36, 103, 75, 131),
]


def refit(rows, metric, method):
    if metric not in ("OR", "RR") or method not in ("DL", "REML"):
        raise ValueError("unknown model")
    if not 3 <= len(rows) <= 5 or any(
        not (0 < a < n and 0 < b < m) for a, n, b, m in rows
    ):
        raise ValueError("requires 3–5 nondegenerate comparisons")
    data = []
    for a, n, b, m in rows:
        if metric == "OR":
            data.append(
                (
                    log(a * (m - b) / (b * (n - a))),
                    1 / a + 1 / b + 1 / (n - a) + 1 / (m - b),
                )
            )
        else:
            data.append((log(a * m / (b * n)), 1 / a + 1 / b - 1 / n - 1 / m))

    def fit(t):
        weights = [1 / (v + t) for _, v in data]
        s = sum(weights)
        mean = sum(w * y for w, (y, _) in zip(weights, data)) / s
        c = s - sum(w * w for w in weights) / s
        residuals = [w * (y - mean) for w, (y, _) in zip(weights, data)]
        score = sum(r * r for r in residuals) - c
        q = sum(r * r / w for r, w in zip(residuals, weights))
        return mean, sqrt(1 / s), q, c, score

    _, _, q, c, score = fit(0)
    tau2 = max(0, (q - len(rows) + 1) / c)
    if method == "REML":
        # Solve restricted likelihood score for these two datasets.
        lo, hi = 0, 1
        if fit(hi)[-1] >= 0:
            raise ValueError("root outside bracket")
        for _ in range(70):
            mid = (lo + hi) / 2
            if fit(mid)[-1] > 0:
                lo = mid
            else:
                hi = mid
        tau2 = hi if score > 0 else 0
    y, se, resid, _, _ = fit(tau2)
    # Unmodified Hartung-Knapp, exact t quantiles to ten digits.
    df = len(rows) - 1
    crit = {2: 4.3026527297, 3: 3.1824463053, 4: 2.7764451052}[df]
    half = crit * se * sqrt(resid / df)
    return {
        "hk_lo": exp(y - half),
        "hk_hi": exp(y + half),
        "estimate": exp(y),
        "lo": exp(y - 1.959964 * se),
        "hi": exp(y + 1.959964 * se),
        "p": erfc(abs(y / se) / sqrt(2)),
        "q": q,
        "tau2": tau2,
    }


if __name__ == "__main__":
    for m, data in [("RR", MACE), ("OR", NAILS)]:
        for method in ("REML", "DL"):
            print(m, method, refit(data, m, method))

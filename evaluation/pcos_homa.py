"""Reconstruct supplemental figure 2, DRSP, DOI 10.1016/j.eurox.2026.100506.

Transcribed summary statistics only. Effects are before/after standardised
changes. They are not randomised comparisons between contraceptives.
"""

import json
from itertools import combinations
from math import erfc, sqrt
from statistics import NormalDist

Z = NormalDist().inv_cdf(0.975)
# Point, CI limits and percentage weight, top to bottom.
PANEL = """2.569 1.907 3.231 7.40
-0.944 -1.582 -0.307 7.42
0.335 -0.056 0.726 7.65
2.000 1.259 2.741 7.30
3.000 2.073 3.927 7.06
0.769 0.385 1.153 7.65
0.220 -0.271 0.711 7.57
-0.393 -0.835 0.050 7.61
0.409 -0.111 0.929 7.54
4.072 2.607 5.536 6.19
-6.000 -7.454 -4.546 6.21
-0.608 -1.259 0.042 7.41
-0.217 -0.585 0.151 7.66
10.564 8.607 12.521 5.33"""
RETRACTED = {4, 5}  # reference 67, two disjoint age strata


def selected(drop=()):
    return [
        tuple(map(float, line.split()))
        for i, line in enumerate(PANEL.splitlines(), 1)
        if i not in drop
    ]


def dl(rows):
    """Re-estimate method-of-moments heterogeneity and random weights."""
    if len(rows) < 2 or any(not l < y < h or w <= 0 for y, l, h, w in rows):
        raise ValueError("invalid summary rows")
    v = [((h - l) / (2 * Z)) ** 2 for _, l, h, _ in rows]
    sw = sum(1 / x for x in v)
    avg = sum(y / x for (y, *_), x in zip(rows, v, strict=True)) / sw
    q = sum((y - avg) ** 2 / x for (y, *_), x in zip(rows, v, strict=True))
    tau2 = max(0.0, (q - len(rows) + 1) / (sw - sum(1 / x**2 for x in v) / sw))
    w = [1 / (x + tau2) for x in v]
    point = sum(y * wt for (y, *_), wt in zip(rows, w, strict=True)) / sum(w)
    se = 1 / sqrt(sum(w))
    return {
        "point": point,
        "lower": point - Z * se,
        "upper": point + Z * se,
        "p": erfc(abs(point) / (sqrt(2) * se)),
        "Q": q,
        "tau2": tau2,
        "weights": [100 * wt / sum(w) for wt in w],
        "printed_weights_point": sum(y * p for y, _, _, p in rows)
        / sum(r[3] for r in rows),
    }


def rounding(rows):
    """Conservative numerical enclosure under rounding to the nearest .001.

    Vary each point and each interval endpoint independently by .0005.
    Q = sum_{i<j} w_i w_j (y_i-y_j)^2 / sum w_i. The denominator of
    the DL estimator is 2 sum_{i<j} w_i w_j / sum w_i. All weights positive.
    Interval arithmetic below ignores correlations between intermediate
    quantities, so these enclosures can be wider than the attainable range.
    """
    eps = 0.0005
    if len(rows) < 2 or any(h - l <= 2 * eps for _, l, h, _ in rows):
        raise ValueError("interval too narrow")
    low, high = [], []
    for _, l, h, _ in rows:
        low.append((2 * Z / (h - l + 2 * eps)) ** 2)
        high.append((2 * Z / (h - l - 2 * eps)) ** 2)
    a = b = c = d = 0.0
    for i, j in combinations(range(len(rows)), 2):
        delta = abs(rows[i][0] - rows[j][0])
        a += low[i] * low[j] * max(0, delta - 2 * eps) ** 2
        b += high[i] * high[j] * (delta + 2 * eps) ** 2
        c += 2 * low[i] * low[j]
        d += 2 * high[i] * high[j]
    tlo = max(0, (a - (len(rows) - 1) * sum(high)) / d)
    thi = max(0, (b - (len(rows) - 1) * sum(low)) / c)
    lower = [1 / (1 / w + thi) for w in low]
    upper = [1 / (1 / w + tlo) for w in high]
    a = b = 0.0
    for (y, *_), lo, hi in zip(rows, lower, upper, strict=True):
        a += min((y - eps) * lo, (y - eps) * hi)
        b += max((y + eps) * lo, (y + eps) * hi)
    mean = (min(a / sum(upper), a / sum(lower)), max(b / sum(upper), b / sum(lower)))
    small, big = Z / sqrt(sum(upper)), Z / sqrt(sum(lower))
    return {
        "point": mean,
        "lower": (mean[0] - big, mean[1] - small),
        "upper": (mean[0] + small, mean[1] + big),
        "tau2": (tlo, thi),
    }


def report():
    data = selected()
    rest = selected(RETRACTED)
    return {
        "plotted": dl(data),
        "without67": dl(rest),
        "plotted_rounding": rounding(data),
        "without67_rounding": rounding(rest),
        "single_row_lower_limits": {
            i: dl(selected({i}))["lower"] for i in range(1, len(data) + 1)
        },
    }


if __name__ == "__main__":
    print(json.dumps(report(), indent=2))

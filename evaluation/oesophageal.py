"""Refit every Figure 2 omission in PMC11706492 and bound display rounding."""

import json
from fractions import Fraction as F
from itertools import combinations
from math import erfc, exp, sqrt

# Reference, log ratio and SE. Preserve the displayed number of digits.
ROWS = (
    (34, "-0.58519", "0.268895"),
    (22, "0.10436", "0.170282"),
    (29, "-0.01613", "0.004923"),
    (20, "-0.01005", "0.229666"),
    (30, "-1.30933", "0.406283"),
    (35, "1.043804", "0.53871"),
    (23, "0.04879", "0.20081"),
    (31, "-0.82098", "0.923115"),
    (21, "-0.38566", "0.115731"),
    (26, "-0.10536", "0.042855"),
    (25, "-0.10536", "0.318059"),
    (33, "-0.96758", "0.551642"),
)


def refit(rows):
    if len(rows) < 2 or len({r[0] for r in rows}) != len(rows):
        raise ValueError("need at least two distinct reference labels")
    if any(float(r[2]) <= 0 for r in rows):
        raise ValueError("positive SE required")
    pairs = [(float(y), 1 / float(s) ** 2) for _, y, s in rows]
    w = sum(b for _, b in pairs)
    center = sum(a * b for a, b in pairs) / w
    q = sum(b * (a - center) ** 2 for a, b in pairs)
    c = w - sum(b * b for _, b in pairs) / w
    tau = max(0, (q - len(rows) + 1) / c)
    rw = [1 / (1 / b + tau) for _, b in pairs]
    m = sum(a * b for (a, _), b in zip(pairs, rw)) / sum(rw)
    se = 1 / sqrt(sum(rw))
    return {
        "ratio": exp(m),
        "lo": exp(m - 1.96 * se),
        "hi": exp(m + 1.96 * se),
        "p": erfc(abs(m) / se / sqrt(2)),
        "Q": q,
        "tau2": tau,
        "weights": {k: b / sum(rw) for (k, _, _), b in zip(rows, rw)},
    }


def limits(s):
    x = F(s)
    h = F(1, 2 * 10 ** len(s.partition(".")[2]))
    return x - h, x + h


def classify(rows):
    """Enclose the upper 95% endpoint relative to one using rational arithmetic.

    Q = sum_{i<j} wi wj (yi-yj)^2 / W, C = 2 sum_{i<j} wi wj / W.
    Bound each term separately, refitting heterogeneity for every omission.
    """
    if len(rows) < 2:
        raise ValueError("too few rows")
    obs = []
    for _, y, s in rows:
        a, b = limits(y)
        l, h = limits(s)
        if l <= 0:
            raise ValueError("nonpositive SE possible")
        obs.append((a, b, l, h, 1 / h**2, 1 / l**2))
    qlo = qhi = clo = chi = 0
    for (a, b, _, _, u, v), (c, d, _, _, r, t) in combinations(obs, 2):
        qlo += u * r * max(0, a - d, c - b) ** 2
        qhi += v * t * max(abs(a - d), abs(b - c)) ** 2
        clo += 2 * u * r
        chi += 2 * v * t
    df = len(rows) - 1
    tmin = max(0, (qlo - df * sum(x[5] for x in obs)) / chi)
    tmax = max(0, (qhi - df * sum(x[4] for x in obs)) / clo)
    ymin = ymax = wmin = wmax = 0
    for a, b, l, h, _, _ in obs:
        low, high = 1 / (h * h + tmax), 1 / (l * l + tmin)
        wmin += low
        wmax += high
        ymin += min(a * low, a * high)
        ymax += max(b * low, b * high)
    if ymax >= 0:
        return "unresolved"
    # Upper log endpoint has sign of weighted numerator + z sqrt(sum weights).
    if ymax**2 > F("1.96") ** 2 * wmax:
        return "below"
    if ymin**2 < F("1.95996") ** 2 * wmin:
        return "crosses"
    return "unresolved"


def report():
    def run(rows):
        return {**refit(rows), "rounding": classify(rows)}

    return {
        "full": run(ROWS),
        "omit": {i: run([r for r in ROWS if r[0] != i]) for i, _, _ in ROWS},
        "omit_26_and_29": run([r for r in ROWS if r[0] not in (26, 29)]),
    }


if __name__ == "__main__":
    print(json.dumps(report(), indent=2))

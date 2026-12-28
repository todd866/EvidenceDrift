"""Test a specific unit error against every printed entry of a prevalence plot.

Only aggregate transcriptions are used. Matching a plot does not identify
its software or make the outcomes comparable.
"""

from math import sqrt
from statistics import NormalDist

# Table 2, references 21–29. Choose the 12-month value in reference 24.
TABLE = (
    (47.8, 134),
    (23, 1733),
    (42, 402),
    (26, 1276),
    (15.49, 273618),
    (34, 100),
    (7.1, 646),
    (18.8, 377),
    (33, 100),
)
# Figure 2, point, confidence limits and percentage weight, in the same order.
PLOT = (
    (0.36, 0.28, 0.44, 10.65),
    (0.01, 0.01, 0.02, 11.44),
    (0.10, 0.07, 0.13, 11.33),
    (0.02, 0.01, 0.03, 11.44),
    (0.00, 0.00, 0.00, 11.45),
    (0.34, 0.25, 0.43, 10.43),
    (0.01, 0.00, 0.02, 11.44),
    (0.05, 0.03, 0.07, 11.38),
    (0.33, 0.24, 0.42, 10.44),
)
Z = NormalDist().inv_cdf(0.975)


def interval(p, v):
    return tuple(round(x, 2) for x in (p, p - Z * sqrt(v), p + Z * sqrt(v)))


def compare_row(printed, *, sample, percent, events=None, same_endpoint):
    """Test rival explanations after checking endpoint, visit and subgroup.

    A two-decimal point and its two limits can match more than one input.
    Keep all matches. A candidate count needs follow-up even when unique.
    """
    if not isinstance(sample, int) or sample <= 0 or not 0 <= percent <= 100:
        raise ValueError("invalid denominator or percentage")
    if events is not None and (
        not isinstance(events, int) or not 0 <= events <= sample
    ):
        raise ValueError("invalid event count")
    if len(printed) != 3 or not printed[1] <= printed[0] <= printed[2]:
        raise ValueError("expected point and limits")
    modes = {}
    if events is not None:
        modes["reported_events"] = events / sample
    if same_endpoint:
        modes["rate"] = percent / 100
        if percent <= sample:
            modes["percent_as_count"] = percent / sample
    matches = tuple(
        name
        for name, p in modes.items()
        if interval(p, p * (1 - p) / sample) == tuple(printed)
    )
    return matches


def replay(table, *, as_events):
    if len(table) < 2 or any(not (0 < x < 100 and n > 0) for x, n in table):
        raise ValueError("expected percentages and positive sample sizes")
    values = [x / n if as_events else x / 100 for x, n in table]
    if not all(0 < p < 1 for p in values):
        raise ValueError("outside interior probability range")
    variances = [p * (1 - p) / n for p, (_, n) in zip(values, table, strict=True)]

    # Restricted likelihood score for a random intercept with known sampling variances.
    def pool(tau2):
        w = [1 / (v + tau2) for v in variances]
        s = sum(w)
        estimate = sum(u * p for u, p in zip(w, values, strict=True)) / s
        score = (
            sum((u * (p - estimate)) ** 2 for u, p in zip(w, values, strict=True))
            - s
            + sum(u * u for u in w) / s
        )
        return score, estimate, w

    lo, hi = 0.0, 1.0
    if pool(hi)[0] > 0:
        raise ArithmeticError("root above bracket")
    for _ in range(80):
        mid = (lo + hi) / 2
        if pool(mid)[0] > 0:
            lo = mid
        else:
            hi = mid
    _, mean, w = pool(lo)
    return {
        "rows": [
            (*interval(p, v), round(100 * u / sum(w), 2))
            for p, v, u in zip(values, variances, w, strict=True)
        ],
        "summary": interval(mean, 1 / sum(w)),
        "point": mean,
        "tau2": lo,
    }


def check():
    def run(as_events):
        result = replay(TABLE, as_events=as_events)
        result["matches"] = [
            sum(a[k] == b[k] for a, b in zip(result["rows"], PLOT, strict=True))
            for k in range(4)
        ]
        return result

    return {"percentage_as_count": run(True), "percentage_as_percentage": run(False)}


if __name__ == "__main__":
    import json

    print(json.dumps(check(), indent=2))

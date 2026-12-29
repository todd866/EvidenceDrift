"""Published forest replay and exposure-unit sensitivity for PMC5589688."""

import json
from collections import Counter
from dataclasses import dataclass, replace
from decimal import ROUND_CEILING
from math import exp, log, sqrt
from statistics import NormalDist

from findings.checks.cox_events import information


@dataclass(frozen=True)
class Contrast:
    ref: int
    exposed: int
    control: int
    estimate: float
    low: float
    high: float
    unit: str
    # Explicitly shared arm, not a match based on a sample size.
    shared: str | None = None


ROWS = (
    Contrast(28, 63119, 75402, 0.990, 0.986, 0.994, "unresolved"),
    Contrast(30, 52698, 32591, 0.830, 0.763, 0.903, "cumulative duration"),
    Contrast(29, 11215, 4197, 1.410, 0.420, 4.732, "use"),
    Contrast(31, 26690, 6228, 0.880, 0.808, 0.958, "duration"),
    Contrast(32, 3963, 6072, 0.567, 0.340, 0.946, "risk ratio", "32-met"),
    Contrast(32, 3963, 751, 0.541, 0.230, 1.274, "risk ratio", "32-met"),
    Contrast(33, 287971, 16217, 0.448, 0.359, 0.559, "use"),
)


def min_events(lo, hi):
    return int((4 * information(lo, hi)).to_integral_value(rounding=ROUND_CEILING))


def pool(rows):
    """Approximate DerSimonian-Laird with normal intervals, using printed endpoints."""
    if len(rows) < 2 or any(not 0 < r.low < r.estimate < r.high for r in rows):
        raise ValueError(
            "need two or more positive contrasts with nondegenerate bounds"
        )
    z = NormalDist().inv_cdf(0.975)
    y = [log(r.estimate) for r in rows]
    v = [(log(r.high / r.low) / (2 * z)) ** 2 for r in rows]
    w = [1 / x for x in v]

    def mean(weights):
        return sum(a * b for a, b in zip(weights, y)) / sum(weights)

    center = mean(w)
    q = sum(a * (b - center) ** 2 for a, b in zip(w, y))
    df = len(rows) - 1
    tau = max(0, (q - df) / (sum(w) - sum(a * a for a in w) / sum(w)))
    rw = [1 / (x + tau) for x in v]
    m = mean(rw)
    width = z / sqrt(sum(rw))
    return {
        "n_rows": len(rows),
        "ratio": exp(m),
        "lo": exp(m - width),
        "hi": exp(m + width),
        "i2": max(0, 1 - df / q) if q else 0,
        "units": dict(Counter(r.unit for r in rows)),
        "shares_arm": any(
            k and n > 1 for k, n in Counter(r.shared for r in rows).items()
        ),
    }


def denominator(rows):
    sizes = {}
    raw = sum(r.exposed + r.control for r in rows)
    repeated = 0
    for r in rows:
        if r.shared is None:
            continue
        if r.shared in sizes:
            if sizes[r.shared] != r.exposed:
                raise ValueError("shared arm size changed")
            repeated += r.exposed
        sizes[r.shared] = r.exposed
    return raw, raw - repeated


def scenarios():
    binary = [
        replace(r, estimate=0.73, low=0.53, high=1.01, unit="use") if r.ref == 31 else r
        for r in ROWS
    ]
    return {
        "as_plotted": ROWS,
        "one_active_control": ROWS[:5] + ROWS[6:],
        "other_active_control": ROWS[:4] + ROWS[5:],
        "use_in_place_of_duration": binary,
        "omit_shared_comparisons": [r for r in binary if r.ref != 32],
        "also_omit_cumulative": [r for r in binary if r.ref not in (30, 32)],
        "use_only": [r for r in binary if r.unit == "use"],
    }


def report():
    return {
        "row_sums": denominator(ROWS),
        "minimum_events": {
            "28": min_events("0.986", "0.994"),
            "30": min_events("0.763", "0.903"),
        },
        "crude_risk_ratios": [(20 / 3963) / (c / n) for c, n in [(54, 6072), (7, 751)]],
        "sensitivity": {key: pool(rows) for key, rows in scenarios().items()},
    }


if __name__ == "__main__":
    print(json.dumps(report(), indent=2))

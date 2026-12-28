"""Check that both arms measure one outcome, and test all nested event counts.

Use aggregate counts (events, exposed, events, controls). Verify population,
timing, grading and arm order against the source before using any constraint.
"""

from math import exp, fsum, log, sqrt
from statistics import NormalDist

from .direction import peters_lower


def validate(row):
    if len(row) != 4 or any(type(c) is not int for c in row):
        raise ValueError("expected four integers")
    a, n, b, m = row
    if min(n, m) <= 0 or not (0 <= a <= n and 0 <= b <= m):
        raise ValueError("invalid binary counts")


def definitions(row, alternatives):
    """Match both event count and denominator on each side, preserving ambiguity."""
    validate(row)
    if not alternatives:
        raise ValueError("supply at least one definition")
    for candidate in alternatives.values():
        validate(candidate)
    active = {key for key, r in alternatives.items() if tuple(r[:2]) == tuple(row[:2])}
    control = {key for key, r in alternatives.items() if tuple(r[2:]) == tuple(row[2:])}
    shared = active & control
    return {
        "active": sorted(active),
        "control": sorted(control),
        "joint": sorted(shared),
        "status": "consistent"
        if shared
        else "crossed"
        if active and control
        else "unresolved",
    }


def rr_interval(row):
    """Log risk ratio interval without continuity correction."""
    validate(row)
    a, n, b, m = row
    if not a * b:
        raise ValueError("undefined log risk ratio")
    rr = a * m / (n * b)
    h = NormalDist().inv_cdf(0.975) * sqrt((1 / a - 1 / n) + (1 / b - 1 / m))
    return rr, exp(log(rr) - h), exp(log(rr) + h)


def mh_ratio(tables):
    """Mantel–Haenszel risk ratio for a common effect, no correction."""
    rows = list(tables)
    for row in rows:
        validate(row)
    num = fsum(a * m / (n + m) for a, n, b, m in rows)
    den = fsum(b * n / (n + m) for a, n, b, m in rows)
    if not den:
        raise ValueError("no control events")
    return num / den


def severity_bounds(others, broad, *, alpha=0.10, limit=100000):
    """Peters lower tail over every informative endpoint nested in broad.

    Other rows and the two denominators remain fixed. A double-zero pair
    contributes no odds ratio. The all-event pair is also uninformative.
    """
    validate(broad)
    cap, n, control, m = broad
    if not 0 < alpha < 1 or (cap + 1) * (control + 1) > limit:
        raise ValueError("invalid cutoff or too many combinations")
    if len(others) < 2:
        raise ValueError("at least two other comparisons required")
    values = []
    for a in range(cap + 1):
        for b in range(control + 1):
            if a + b in (0, n + m):
                continue
            values.append((peters_lower([*others, (a, n, b, m)]), a, b))
    if not values:
        raise ValueError("no informative pairs")
    lo, hi = min(values), max(values)
    return {
        "pairs": len(values),
        "flags": sum(x[0] < alpha for x in values),
        "minimum": lo[0],
        "at_min": lo[1:],
        "maximum": hi[0],
        "at_max": hi[1:],
    }

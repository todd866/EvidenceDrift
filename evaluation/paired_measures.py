"""Bounds from trial-arm tables. No reconstructed individual records."""

from itertools import product
from math import prod

from .endpoint_audit import validate


def printed(n, percent, scale=1):
    """Possible counts when percent/scale was rounded to its last place.

    Integer arithmetic includes half ties on either side. An explicit
    '<1' indicates a positive rate strictly less than one percent.
    """
    if type(n) is not int or n <= 0 or type(scale) is not int or scale <= 0:
        raise ValueError("invalid denominator or scale")
    if percent == "<1" and scale == 1:
        return range(1, (n - 1) // 100 + 1)
    if type(percent) is not int or not 0 <= percent <= 100 * scale:
        raise ValueError("invalid percentage")
    lo = max(0, ((2 * percent - 1) * n + 200 * scale - 1) // (200 * scale))
    hi = min(n, ((2 * percent + 1) * n) // (200 * scale))
    return range(lo, hi + 1)


def percent_signature(row, displayed):
    """Compare each putative count with a whole percent and its inverse.

    Equality alone is inconclusive when a number works in both units.
    A mismatch can also indicate a different population or measurement.
    """
    validate(row)
    if len(displayed) != 2 or any(type(p) is not int for p in displayed):
        raise ValueError("need two whole percentages")

    def classify(k, n, p):
        if k in printed(n, p):
            return "ambiguous" if k == p else "count"
        return "percent_only" if k == p else "neither"

    a, n, b, m = row
    return classify(a, n, displayed[0]), classify(b, m, displayed[1])


def grouped_grades(n, total, grades, *, limit=100000):
    """Allowed (all, severe) counts for four disjoint maximum-grade cells.

    A literal zero denotes no events here. Use only when a trial gives
    grades 1–4, the same denominator, and one maximum grade per patient.
    """
    if len(grades) != 4:
        raise ValueError("need grades one through four")
    all_counts = printed(n, total)
    ranges = [(0,) if type(p) is int and p == 0 else printed(n, p) for p in grades]
    if prod(map(len, ranges)) > limit:
        raise ValueError("too many grade combinations")
    result = {
        (i + j + k + l, k + l)
        for i, j, k, l in product(*ranges)
        if i + j + k + l in all_counts
    }
    if not result:
        raise ValueError("incompatible grade totals")
    return sorted(result)


def exclusive_bounds(n, first, second):
    """Sharp bounds for first but not second with a common population."""
    validate((first, n, second, n))
    return max(0, first - second), min(first, n - second)


def contrasts(row):
    """Risk ratio, then absolute difference in proportions."""
    validate(row)
    a, n, b, m = row
    if not b:
        raise ValueError("positive control risk required")
    return a * m / (b * n), a / n - b / m


def compare_measures(rows_a, rows_b):
    """Range over paired aggregate tables, without assigning probabilities."""
    if not rows_a or not rows_b:
        raise ValueError("empty alternatives")
    if len({(n, m) for _, n, _, m in [*rows_a, *rows_b]}) != 1:
        raise ValueError("arm sizes differ")
    contrasts_a = [contrasts(r) for r in rows_a]
    contrasts_b = [contrasts(r) for r in rows_b]

    def span(values):
        return [min(values), max(values)]

    def ranges(values):
        rr, rd = zip(*values, strict=True)
        return {"ratio": span(rr), "difference": span(rd)}

    result = {"events": ranges(contrasts_a), "lab": ranges(contrasts_b)}
    for index, arm in [(0, "active"), (2, "control")]:
        pairs = [
            exclusive_bounds(b[index + 1], b[index], a[index])
            for a, b in product(rows_a, rows_b)
        ]
        result[arm + "_lab_only"] = [min(x for x, _ in pairs), max(y for _, y in pairs)]
    return result

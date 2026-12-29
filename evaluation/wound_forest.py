"""PMC10881542 Figures 2 and 3. Review reference numbers follow Table 1."""

import csv
import json
from math import sqrt
from pathlib import Path

from .inverse_variance import pool


def hedges(a, b, n, c, d, m):
    total = n + m
    if min(n, m) < 2 or min(b, d) < 0:
        raise ValueError("bad arm")
    pooled = sqrt(((n - 1) * b * b + (m - 1) * d * d) / (total - 2))
    if not pooled:
        raise ValueError("zero pooled SD")
    g = (a - c) / pooled * (1 - 3 / (4 * total - 9))
    return g, 1 / n + 1 / m + g * g / (2 * (total - 3.94))


def contrasts():
    out = {}
    with Path(__file__).with_suffix(".csv").open() as f:
        for fig, arm, ref, a, b, n, c, d, m in csv.reader(f):
            key = fig + arm, int(ref)
            if key in out:
                raise ValueError("duplicate comparison")
            out[key] = hedges(float(a), float(b), int(n), float(c), float(d), int(m))
    return out


def report():
    rows = contrasts()
    results = {}
    for group in ("2A", "2B", "3A", "3B", "2", "3"):
        for label, omit in (
            ("plotted", {30, 34, 35} if group in ("2A", "2") else set()),
            ("all", set()),
        ):
            if label == "all" and group != "2A":
                continue
            for drop in (False, True):
                vals = [
                    v
                    for (g, r), v in rows.items()
                    if g.startswith(group)
                    and not (g == "2A" and r in omit)
                    and not (drop and r == 33)
                ]
                results[group + "_" + label + ("_without_33" if drop else "")] = pool(
                    vals
                )
    return results


if __name__ == "__main__":
    print(json.dumps(report(), indent=2))

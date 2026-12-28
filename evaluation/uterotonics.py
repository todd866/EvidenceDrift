"""Reconstruct Figures 3–9 in DOI 10.1007/s00404-025-08014-6.

A is the plotted carbetocin arm. B is the comparator as plotted. Reference
numbers refer to this review, even where the plot year differs from the
journal year. Keep the printed analysis distinct from any sensitivity run.
"""

import csv
import json
from collections import defaultdict
from dataclasses import dataclass, replace
from math import erfc, exp, isfinite, log, sqrt
from pathlib import Path
from statistics import NormalDist

Z = NormalDist().inv_cdf(0.975)
FILE = Path(__file__).with_name("uterotonic_rows.csv")
RETRACTED = 19
COMBINATION = 20


@dataclass(frozen=True)
class Row:
    figure: int
    outcome: str
    reference: int
    n_a: int
    n_b: int
    # Either event counts or (mean, SD) for each arm.
    values: tuple


def read(path=FILE):
    groups = defaultdict(list)
    seen = set()
    with path.open(newline="") as f:
        for d in csv.DictReader(f):
            fig, ref, a, b = (int(d[k]) for k in ("figure", "reference", "n_a", "n_b"))
            key = (fig, d["outcome"], ref)
            if key in seen or min(a, b) < 2 or not 15 <= ref <= 28:
                raise ValueError("duplicate row or invalid trial")
            seen.add(key)
            binary = [d["events_a"], d["events_b"]]
            continuous = [d[k] for k in ("mean_a", "sd_a", "mean_b", "sd_b")]
            if fig in (3, 4) and not any(binary):
                vals = tuple(map(float, continuous))
                if not all(map(isfinite, vals)) or min(vals[1], vals[3]) <= 0:
                    raise ValueError("invalid mean or SD")
            elif 5 <= fig <= 9 and not any(continuous):
                vals = tuple(map(int, binary))
                if not (0 <= vals[0] <= a and 0 <= vals[1] <= b):
                    raise ValueError("invalid event count")
            else:
                raise ValueError("incompatible measures")
            groups[fig].append(Row(fig, d["outcome"], ref, a, b, vals))
    return dict(groups)


def pool(rows):
    """RevMan-style random effects. For binary outcomes use the corrected
    Mantel–Haenszel centre for Q and log-OR inverse variances for the fit.
    The Figure 9 grand row is replicated only to diagnose its inputs.
    """
    if not rows or len({x.figure for x in rows}) != 1:
        raise ValueError("expected one nonempty plot")
    binary = rows[0].figure >= 5
    effects = []
    top = bottom = 0.0
    for x in rows:
        if not binary:
            a, s, b, t = x.values
            effects.append((a - b, s * s / x.n_a + t * t / x.n_b))
        else:
            a, c = x.values
            b, d = x.n_a - a, x.n_b - c
            if a + c == 0 or b + d == 0:
                continue
            if min(a, b, c, d) == 0:
                a, b, c, d = (v + 0.5 for v in (a, b, c, d))
            total = a + b + c + d
            top += a * d / total
            bottom += b * c / total
            effects.append((log(a * d / (b * c)), 1 / a + 1 / b + 1 / c + 1 / d))
    if len(effects) < 2:
        raise ValueError("insufficient estimable studies")
    w = sum(1 / v for _, v in effects)
    centre = log(top / bottom) if binary else sum(y / v for y, v in effects) / w
    q = sum((y - centre) ** 2 / v for y, v in effects)
    df = len(effects) - 1
    tau2 = max(0.0, (q - df) / (w - sum(1 / v**2 for _, v in effects) / w))
    precision = sum(1 / (v + tau2) for _, v in effects)
    estimate = sum(y / (v + tau2) for y, v in effects) / precision
    se = 1 / sqrt(precision)
    scale = exp if binary else float
    return {
        "rows": len(rows),
        "estimable": len(effects),
        "entries": sum(x.n_a + x.n_b for x in rows),
        "point": scale(estimate),
        "lower": scale(estimate - Z * se),
        "upper": scale(estimate + Z * se),
        "p": erfc(abs(estimate) / (se * sqrt(2))),
        "Q": q,
        "tau2": tau2,
        "I2": 100 * max(0.0, 1 - df / q) if q else 0.0,
    }


def union_bounds(rows, required=None):
    """Sharp bounds conditional on binary outcomes in the same study arm.

    Minimum by nesting events. Maximum by filling unused places before
    overlapping. With required=None the endpoint menu can differ by trial.
    """
    groups = defaultdict(dict)
    for r in rows:
        if len(r.values) != 2 or r.outcome in groups[r.reference]:
            raise ValueError("expected one binary row per study and outcome")
        groups[r.reference][r.outcome] = r
    totals = [[0, 0, 0], [0, 0, 0]]
    trials = []
    for ref, by_name in sorted(groups.items()):
        if required is not None and not required <= by_name.keys():
            continue
        study = [v for k, v in by_name.items() if required is None or k in required]
        if len({(x.n_a, x.n_b) for x in study}) != 1:
            raise ValueError("no common study denominators")
        trials.append(ref)
        for j, n in enumerate((study[0].n_a, study[0].n_b)):
            events = [x.values[j] for x in study]
            if min(events) < 0 or max(events) > n:
                raise ValueError("impossible count")
            totals[j][0] += max(events)
            totals[j][1] += min(n, sum(events))
            totals[j][2] += n
    if not trials:
        raise ValueError("no eligible studies")
    (a, b, n), (c, d, m) = totals
    return {
        "trials": trials,
        "arm_a": [a, b, n],
        "arm_b": [c, d, m],
        "rd": [a / n - d / m, b / n - c / m],
    }


def sensitivity(rows, *, correct_n, align, drop=()):
    out = []
    for x in rows:
        if x.reference in drop:
            continue
        if correct_n and x.reference == 23:
            x = replace(x, n_b=60)
        if align and x.reference == 28:
            # Baseline to 24 h: 10.7 -> 10.2 vs 10.9 -> 10.0.
            # Preserve plotted SDs. Change SDs cannot be derived from means.
            a, s, b, t = x.values
            x = replace(x, values=(-a, s, -b, t))
        out.append(x)
    return pool(out)


def report():
    plots = read()
    before = {f: pool(x) for f, x in plots.items()}
    after = {
        f: pool([r for r in x if r.reference != RETRACTED]) for f, x in plots.items()
    }
    hb = plots[4]
    variants = {}
    for n in [False, True]:
        for align in [False, True]:
            rows = {}
            for label, exclude in [
                ("all", ()),
                ("without19", (19,)),
                ("without19and20", (19, 20)),
            ]:
                rows[label] = sensitivity(hb, correct_n=n, align=align, drop=exclude)
            variants[f"n{60 if n else 130}_{'aligned' if align else 'printed'}"] = rows
    side = plots[9]
    return {
        "printed": before,
        "without19": after,
        "haemoglobin": variants,
        "haemoglobin_omit_one": {
            r.reference: pool([x for x in hb if x != r]) for r in hb
        },
        "symptoms": {
            k: pool([x for x in side if x.outcome == k])
            for k in sorted({x.outcome for x in side})
        },
        "union": {
            name: {
                "listed": union_bounds(group),
                "common": union_bounds(group, {"nausea", "headache"}),
            }
            for name, group in [
                ("all", side),
                ("without19", [x for x in side if x.reference != 19]),
                ("without19and20", [x for x in side if x.reference not in {19, 20}]),
            ]
        },
    }


if __name__ == "__main__":
    print(json.dumps(report(), indent=2))

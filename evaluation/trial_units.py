"""Separate trial identifiers, shared control candidates and comparison rows."""

import re
from collections import defaultdict
from math import exp, fsum, log, sqrt
from statistics import NormalDist

CONTROL = ("net_i", "net_c", "t1", "t2", "r2", "n2", "Citation")


def unit(row, mode):
    """Within one outcome. Every incompletely linked comparison stands alone."""
    identity = row["Registration number"].strip()
    single = ("row", row["studyid"])
    if not re.fullmatch("NCT[0-9]{8}", identity):
        return single
    if mode == "id":
        return (identity,)
    detail = tuple(row[k] for k in CONTROL)
    if mode == "complete" and any(v.strip() in ("", "NA") for v in detail):
        return single
    return (identity, *detail)


def support(rows, mode="complete", minimum=10):
    """Screen each analysis separately, then apply the review's 'any' rule."""
    if mode not in ("id", "as_recorded", "complete") or minimum < 1:
        raise ValueError("invalid grouping or threshold")
    keys, reviews = defaultdict(set), defaultdict(set)
    size, parent, seen = defaultdict(int), {}, set()
    for r in rows:
        ma, sr, study = r["maid"], r["srid"], r["studyid"]
        if not (ma and sr and study) or study in seen:
            raise ValueError("missing key or repeated row ID")
        seen.add(study)
        if parent.setdefault(ma, sr) != sr:
            raise ValueError("ambiguous review ID")
        size[ma] += 1
        reviews[sr].add(ma)
        keys[ma].add(unit(r, mode))
    if not size or min(size.values()) < minimum:
        raise ValueError("expected a frame already screened on comparison counts")
    below = {ma for ma in size if len(keys[ma]) < minimum}
    return {
        "analyses": len(keys),
        "reviews": len(reviews),
        "changed": sum(len(keys[k]) < size[k] for k in keys),
        "below": len(below),
        "reviews_below": sorted(
            (sr for sr, mas in reviews.items() if mas <= below), key=int
        ),
        "counts": {k: len(v) for k, v in keys.items()},
    }


def combine_doses(rows):
    """One endpoint with disjoint active arms per report and a shared comparator.

    Requires independent confirmation of study structure. Never use it to
    combine overlapping follow-ups, different drugs or unknown reports.
    """
    by = defaultdict(list)
    if not rows or len({x["maid"] for x in rows}) != 1:
        raise ValueError("one nonempty outcome required")
    if len({x["studyid"] for x in rows}) != len(rows):
        raise ValueError("reused input row")
    for x in rows:
        if any(x[k].strip() in ("", "NA") for k in CONTROL):
            raise ValueError("incomplete matching fields")
        by[x["Citation"]].append(x)
    out = []
    for group in by.values():
        if (
            len({tuple(x[k] for k in (*CONTROL, "Registration number")) for x in group})
            != 1
        ):
            raise ValueError("conflicting arms or registration in a report")
        counts = [tuple(int(x[k]) for k in ("r1", "n1", "r2", "n2")) for x in group]
        if any(
            min(n, m) < 1 or not (0 <= a <= n and 0 <= b <= m) for a, n, b, m in counts
        ):
            raise ValueError("invalid binary counts")
        out.append(
            (sum(c[0] for c in counts), sum(c[1] for c in counts), *counts[0][2:])
        )
    return out


def random_rr(tables):
    """Random-effects RR. Use a Mantel-Haenszel centre for Q, then DL weights.

    Restricted to complete positive cells. No imputation or continuity correction.
    """
    if len(tables) < 2 or any(not (0 < a < n and 0 < b < m) for a, n, b, m in tables):
        raise ValueError("need two or more comparisons with positive cells")
    x = fsum(a * m / (n + m) for a, n, b, m in tables)
    y = fsum(b * n / (n + m) for a, n, b, m in tables)
    centre = log(x / y)
    pairs = [
        (log(a * m / (n * b)), 1 / (1 / a - 1 / n + 1 / b - 1 / m))
        for a, n, b, m in tables
    ]
    q = fsum(w * (v - centre) ** 2 for v, w in pairs)
    total = fsum(w for _, w in pairs)
    tau2 = max(
        0, (q - len(tables) + 1) / (total - fsum(w * w for _, w in pairs) / total)
    )
    adj = [(v, 1 / (1 / w + tau2)) for v, w in pairs]
    mass = fsum(w for _, w in adj)
    point = fsum(v * w for v, w in adj) / mass
    width = NormalDist().inv_cdf(0.975) / sqrt(mass)
    return [exp(v) for v in (point, point - width, point + width)]

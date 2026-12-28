"""Bound a pooled contrast when each source key may contribute only once.

Each input is an admissible matched comparison of two aggregate estimates.
'left' and 'right' identify sources. 'a' and 'b' identify the two inputs
(e.g. row keys). 'delta' is left minus right on the log scale. 'weight' is
positive, usually the reciprocal variance of the difference. No independence
assumption or choice of source key is verified by the enumeration.
"""

import csv
import json
import sys
from collections import defaultdict
from dataclasses import dataclass
from math import exp, fsum, isfinite


@dataclass(frozen=True)
class Edge:
    left: str
    right: str
    a: str
    b: str
    delta: float
    weight: float


def complete_pairs(choices, *, max_steps=5_000_000):
    """Choose one edge per left source with no right source repeated.

    The two source sets must be disjoint. Empty inputs yield no selections.
    A failed cover raises, as does hitting the search limit. Consumers must
    exhaust the iterator before describing a range as complete.
    """
    by = defaultdict(list)
    sources = {}
    pairs = set()
    for e in choices:
        for source, row in ((e.left, e.a), (e.right, e.b)):
            if (
                not source.strip()
                or not row.strip()
                or source.strip() != source
                or row.strip() != row
            ):
                raise ValueError("missing or untrimmed key")
            if sources.setdefault(row, source) != source:
                raise ValueError("one row has multiple source keys")
        if not isfinite(e.delta) or not isfinite(e.weight) or e.weight <= 0:
            raise ValueError("nonfinite estimate or invalid weight")
        if (e.a, e.b) in pairs:
            raise ValueError("duplicate pair of row keys")
        pairs.add((e.a, e.b))
        by[e.left].append(e)
    if not by:
        return
    if set(by) & {e.right for group in by.values() for e in group}:
        raise ValueError("source occurs on both sides")
    keys = sorted(by, key=lambda t: len(by[t]))
    if len(keys) > 500:
        raise ValueError("too many left sources for exact enumeration")
    steps = 0

    def extend(i, seen, selected):
        nonlocal steps
        if i == len(keys):
            yield tuple(selected)
            return
        for e in by[keys[i]]:
            steps += 1
            if steps > max_steps:
                raise ValueError("search limit reached before enumeration finished")
            if e.right not in seen:
                yield from extend(i + 1, seen | {e.right}, [*selected, e])

    found = False
    for selection in extend(0, set(), []):
        found = True
        yield selection
    if not found:
        raise ValueError("no matching covers all comparator sources")


def bounds(choices, *, max_steps=5_000_000):
    """Exhaust the search, returning extrema and the input keys that attain them."""
    count = 0
    stats = {
        s: {"above": 0, "below": 0, "ties": 0, "min": None, "max": None}
        for s in ("equal", "precision")
    }
    size = 0
    for matching in complete_pairs(choices, max_steps=max_steps):
        count += 1
        size = len(matching)
        scores = {
            "equal": fsum(e.delta for e in matching) / size,
            "precision": fsum(e.weight * e.delta for e in matching)
            / fsum(e.weight for e in matching),
        }
        for k, score in scores.items():
            if not isfinite(score):
                raise ValueError("nonfinite pooled log contrast")
            val = stats[k]
            val[
                "above" if score > 1e-12 else "below" if score < -1e-12 else "ties"
            ] += 1
            for end in ("min", "max"):
                old = val[end]
                if old is None or (
                    score < old["log"] if end == "min" else score > old["log"]
                ):
                    ratio = exp(score)
                    if not isfinite(ratio) or ratio == 0:
                        raise ValueError("ratio outside floating point range")
                    val[end] = {
                        "log": score,
                        "ratio": ratio,
                        "pairs": [(e.a, e.b) for e in matching],
                    }
    return {"selections": count, "pairs_per_selection": size, **stats}


def load(stream):
    table = csv.DictReader(stream)
    required = {"left", "right", "a", "b", "delta", "weight"}
    if set(table.fieldnames or []) != required or len(table.fieldnames) != len(
        required
    ):
        raise ValueError("expected left,right,a,b,delta,weight")
    for r in table:
        if None in r or None in r.values():
            raise ValueError("malformed record")
        yield Edge(
            r["left"], r["right"], r["a"], r["b"], float(r["delta"]), float(r["weight"])
        )


if __name__ == "__main__":
    print(json.dumps(bounds(load(sys.stdin)), allow_nan=False, indent=2))

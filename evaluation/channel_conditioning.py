"""Post hoc checks of how trial mix changes the observed linkage gap."""

import json
import sys
from collections import Counter, defaultdict
from decimal import Decimal
from pathlib import Path

from evaluation.channel_fetch import collect, fetch_publications, trial_id
from evaluation.channel_primary import numeric, primary
from evaluation.channel_selection import fields, outcomes


def cohort(items, stats, pubs):
    for x in items:
        m = stats.get(trial_id(x), [])
        if len(m) != 1 or len(m[0]) != 1:
            continue
        a = m[0][0]
        op, v = numeric(a["pValue"])
        if op != "=" or v == Decimal(".05"):
            continue
        sponsor, (year, phase, size, timing, model, mask) = fields(x)
        yield (
            v,
            (sponsor, phase, size, year, timing, model, mask, a["nonInferiorityType"]),
            outcomes(x, pubs),
        )


def contrast(rows, depth):
    cells = defaultdict(lambda: [Counter(), Counter()])
    for v, c, flags in rows:
        bucket = cells[c[:depth]][int(v > Decimal(".05"))]
        bucket["n"] += 1
        bucket.update(flags)
    kept = [v for v in cells.values() if min(c["n"] for c in v) > 0]
    n = [sum(v[i]["n"] for v in kept) for i in (0, 1)]
    if not kept:
        return None
    result = {"n": n, "cells": len(kept)}
    for name in ("single", "background", "candidate"):
        rates = [
            sum((v[0]["n"] + v[1]["n"]) * v[i][name] / v[i]["n"] for v in kept) / sum(n)
            for i in (0, 1)
        ]
        result[name] = [round(100 * x, 4) for x in (*rates, rates[0] - rates[1])]
    return result


if __name__ == "__main__":
    root = Path(sys.argv[1])
    items = list(collect(root / "channels"))
    rows = list(
        cohort(
            items,
            primary(items, root / "channel-primary"),
            fetch_publications(items, root / "channel-pubmed"),
        )
    )
    for label, part in [
        ("all", rows),
        ("near", [r for r in rows if Decimal(".025") <= r[0] <= Decimal(".075")]),
        ("superiority", [r for r in rows if r[1][-1] == "SUPERIORITY"]),
    ]:
        for d in (0, 1, 3, 4, 8):
            print(label, d, json.dumps(contrast(part, d)))

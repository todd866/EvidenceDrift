"""Primary p value availability and sensitivity of trial-report linkage."""

import hashlib
import json
import re
import sys
import time
from collections import Counter, defaultdict
from decimal import Decimal
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import urlopen

from evaluation.channel_fetch import collect, fetch_publications, treatment, trial_id
from evaluation.channel_selection import fields, outcomes


def primary(items, folder, online=False):
    ids = sorted(trial_id(x) for x in items if treatment(x) and x["hasResults"])
    folder.mkdir(exist_ok=True)
    out = {}
    for j in range(0, len(ids), 100):
        part = ids[j : j + 100]
        url = "https://clinicaltrials.gov/api/v2/studies?" + urlencode(
            {
                "query.id": " OR ".join(part),
                "fields": "NCTId,OutcomeMeasureType,OutcomeAnalysis",
                "pageSize": 100,
            }
        )
        path = folder / (hashlib.sha256(url.encode()).hexdigest() + ".json")
        if not path.exists():
            if not online:
                raise ValueError("missing outcome batch")
            for attempt in range(5):
                try:
                    time.sleep(1 + attempt * 3)
                    with urlopen(url, timeout=70) as resp:
                        raw = resp.read()
                    rows = json.loads(raw)["studies"]
                    if sorted(map(trial_id, rows)) != part:
                        raise ValueError("different IDs")
                    stats = {}
                    for x in rows:
                        measures = (
                            x.get("resultsSection", {})
                            .get("outcomeMeasuresModule", {})
                            .get("outcomeMeasures", [])
                        )
                        stats[trial_id(x)] = [
                            [
                                {
                                    k: a.get(k)
                                    for k in (
                                        "pValue",
                                        "nonInferiorityType",
                                        "statisticalMethod",
                                    )
                                }
                                for a in m.get("analyses", [])
                            ]
                            for m in measures
                            if m.get("type") == "PRIMARY"
                        ]
                    tmp = path.with_suffix(".part")
                    tmp.write_text(
                        json.dumps(
                            {"stats": stats, "digest": hashlib.sha256(raw).hexdigest()},
                            sort_keys=True,
                        )
                    )
                    tmp.replace(path)
                    break
                except Exception as e:
                    print(j, str(e)[:110], flush=True)
                    if attempt == 4:
                        raise
        stats = json.loads(path.read_text())["stats"]
        if sorted(stats) != part:
            raise ValueError("cache mismatch")
        out.update(stats)
        if j % 1000 == 0:
            print(j, len(out), file=sys.stderr, flush=True)
    return out


def numeric(v):
    if v is None or not str(v).strip():
        return "missing", None
    s = str(v).strip().replace(" ", "").replace("≤", "<=").replace("≥", ">=")
    m = re.fullmatch(
        r"([<>]=?|=)?((?:[0-9]+(?:\.[0-9]*)?|\.[0-9]+)(?:[eE][+-]?[0-9]{1,3})?)", s
    )
    if not m:
        return "invalid", None
    x = Decimal(m[2])
    if not 0 <= x <= 1 or (m[1] == "<" and x == 0) or (m[1] == ">" and x == 1):
        return "invalid", None
    return (m[1] or "="), x


def side(value, cut):
    op, x = numeric(value)
    if x is None:
        return op
    if op == "=":
        return "low" if x < cut else "high" if x > cut else "equal"
    if op[0] == "<" and (x < cut or (op == "<" and x == cut)):
        return "low"
    if op[0] == ">" and (x > cut or (op == ">" and x == cut)):
        return "high"
    return "ambiguous"


def comparisons(items, stats, pubs):
    summary = Counter()
    tests = defaultdict(Counter)
    half = Decimal(".05")
    for x in items:
        if not treatment(x) or not x["hasResults"]:
            continue
        k = trial_id(x)
        measures = stats[k]
        analyses = [a for m in measures for a in m]
        summary["posted"] += 1
        summary["no_analysis"] += not analyses
        summary["multiple_analyses"] += len(analyses) > 1
        summary["multiple_primary"] += len(measures) > 1
        sides = Counter(side(a["pValue"], half) for a in analyses)
        summary["multiple_classified"] += sides["low"] + sides["high"] >= 2
        summary["straddle"] += bool(sides["low"] and sides["high"])
        summary["within_measure_straddle"] += any(
            {"low", "high"} <= {side(a["pValue"], half) for a in m} for m in measures
        )
        if len(measures) != 1 or len(analyses) != 1:
            continue
        summary["single_analysis"] += 1
        a = analyses[0]
        v = a["pValue"]
        op, p = numeric(v)
        summary[
            "single_"
            + (side(v, half) if op == "=" else op if p is None else "inequality")
        ] += 1
        group = "industry" if fields(x)[0] else "other"
        flags = outcomes(x, pubs)
        for label, cut in (
            ("exact", half),
            ("near", half),
            ("superiority", half),
            ("bounded", half),
            ("01", Decimal(".01")),
            ("10", Decimal(".10")),
        ):
            if label != "bounded" and op != "=":
                continue
            if label == "superiority" and a["nonInferiorityType"] != "SUPERIORITY":
                continue
            if label == "near" and not Decimal(".025") <= p <= Decimal(".075"):
                continue
            s = side(v, cut)
            if s not in {"low", "high"}:
                continue
            for pop in ("all", group):
                row = tests[f"{label}/{pop}/{s}"]
                row["total"] += 1
                row.update(flags)
    return {"flow": dict(summary), "tests": dict(tests)}


if __name__ == "__main__":
    root = Path(sys.argv[1])
    items = list(collect(root / "channels"))
    stats = primary(items, root / "channel-primary", "--fetch" in sys.argv)
    pubs = fetch_publications(items, root / "channel-pubmed")
    print(json.dumps(comparisons(items, stats, pubs), sort_keys=True, indent=2))

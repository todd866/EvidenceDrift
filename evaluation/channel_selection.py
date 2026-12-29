"""Describe selection into observable channels without inferring a trial's outcome."""

import json
import sys
from bisect import bisect_right
from collections import Counter, defaultdict
from pathlib import Path

from evaluation.channel_fetch import (
    candidates,
    collect,
    fetch_publications,
    references,
    treatment,
    trial_id,
)


def fields(x):
    p = x["protocolSection"]
    d = p["designModule"]
    s = p["statusModule"]
    i = d["designInfo"]
    e = d.get("enrollmentInfo", {})
    phase = "+".join(d.get("phases", [])) or "UNKNOWN"
    n = e.get("count", 0) if e.get("type") == "ACTUAL" else 0
    a = s.get("studyFirstSubmitDate", "")
    b = s.get("startDateStruct", {}).get("date", "")
    timing = (
        "unknown"
        if not a or not b
        else "same"
        if len(a) == 10 and a == b
        else "overlap"
        if a.startswith(b) or b.startswith(a)
        else "before"
        if a < b
        else "after"
    )
    year = s["primaryCompletionDateStruct"]["date"][:4]
    if (
        s["overallStatus"] != "COMPLETED"
        or i["allocation"] != "RANDOMIZED"
        or not 2018 <= int(year) <= 2022
    ):
        raise ValueError("ineligible")
    return p["sponsorCollaboratorsModule"]["leadSponsor"]["class"] == "INDUSTRY", (
        year,
        phase,
        bisect_right([1, 50, 100, 250, 500], n),
        timing,
        i.get("interventionModel", "?"),
        i.get("maskingInfo", {}).get("masking", "?"),
    )


def outcomes(x, pubs):
    r = references(x)
    candidates_r = candidates(x)
    k = trial_id(x)
    posted = x["hasResults"]
    if not isinstance(posted, bool):
        raise TypeError("missing posting flag")
    flags = {
        "posted": posted,
        "background": bool(r.get("BACKGROUND")),
        "submitted": bool(r.get("RESULT")),
        "derived": bool(r.get("DERIVED")),
        "candidate": bool(candidates_r),
        "union": posted or bool(candidates_r),
        "both": posted and bool(candidates_r),
        "neither": not posted and not candidates_r,
    }
    if pubs is None:
        return flags

    def strong(m):
        return (
            not m["protocol"]
            and "Randomized Controlled Trial" in m["types"]
            and "Retracted Publication" not in m["types"]
            and "Clinical Trial Protocol" not in m["types"]
        )

    pm = [pubs[v] for v in candidates_r if v in pubs]

    def ids(m):
        return set(m["nct"]) | set(m["abstract"])

    linked = any(k in ids(m) for m in pm)
    tagged = any(strong(m) and k in ids(m) for m in pm)
    single = any(strong(m) and {k} == ids(m) for m in pm)
    flags.update(
        linked=linked,
        tagged=tagged,
        single=single,
        strict_union=posted or single,
        strict_both=posted and single,
        strict_neither=not posted and not single,
        strict_only=single and not posted,
    )
    return flags


def index(items):
    index = {}
    for x in items:
        k = trial_id(x)
        if k in index:
            raise ValueError("duplicate")
        index[k] = x
    return index


def changes(old, new):
    a, b = index(old), index(new)
    t = {k for k, x in a.items() if treatment(x)}
    u = {k for k, x in b.items() if treatment(x)}
    common = t & u
    delta = Counter()
    for k in common:
        f, g = a[k], b[k]
        if f["hasResults"] != g["hasResults"]:
            delta["posted"] += 1
        if fields(f) != fields(g):
            delta["sponsor_or_strata"] += 1
        if f["protocolSection"] != {
            x: y for x, y in g["protocolSection"].items() if x != "referencesModule"
        }:
            delta["protocol"] += 1
    return {
        "old": len(a),
        "new": len(b),
        "lost": len(a.keys() - b.keys()),
        "added": len(b.keys() - a.keys()),
        "old_t": len(t),
        "new_t": len(u),
        "lost_t": len(t - u),
        "added_t": len(u - t),
        "common": len(common),
        "drift": dict(delta),
    }


def report(items, pubs=None, depth=6, minimum=1):
    cells = defaultdict(lambda: [Counter(), Counter()])
    citing = Counter()
    for x in items:
        if not treatment(x):
            continue
        industry, cell = fields(x)
        row = cells[cell[:depth]][int(not industry)]
        row["total"] += 1
        row.update(outcomes(x, pubs))
        citing.update(candidates(x))
    kept = [v for v in cells.values() if min(c["total"] for c in v) >= minimum]
    if not kept:
        raise ValueError("no shared strata")
    total = sum(c["total"] for v in kept for c in v)
    summary = {}
    for field in kept[0][0]:
        count = [sum(v[i][field] for v in kept) for i in (0, 1)]
        rates = [
            sum(
                (a["total"] + b["total"]) * (a, b)[i][field] / (a, b)[i]["total"]
                for a, b in kept
            )
            / total
            for i in (0, 1)
        ]
        summary[field] = [
            *count,
            *[round(100 * x, 4) for x in (*rates, rates[0] - rates[1])],
        ]
    return {
        "cells": len(kept),
        "rows": summary,
        "input_pmids": {
            "distinct": len(citing),
            "links": sum(citing.values()),
            "multiple": sum(n > 1 for n in citing.values()),
            "missing": len(citing.keys() - pubs.keys()) if pubs is not None else None,
        },
    }


def frozen(old, new, extra):
    # Retain prior protocol and posting fields, attaching only updated references.
    lookup = index([*new, *extra])
    for x in old:
        if not treatment(x):
            continue
        r = lookup[trial_id(x)]["protocolSection"].get("referencesModule", {})
        yield {**x, "protocolSection": {**x["protocolSection"], "referencesModule": r}}


def analyse(items, pubs):
    return {
        name: report(items, pubs, depth, minimum)
        for name, depth, minimum in (
            ("raw", 0, 1),
            ("phase_year", 2, 1),
            ("size", 3, 1),
            ("timing", 4, 1),
            ("matched", 6, 1),
            ("five", 6, 5),
        )
    }


def replay(root, baseline=False):
    new = list(collect(root / "channels"))
    pubs = fetch_publications(new, root / "channel-pubmed")
    result = {"current": analyse(new, pubs)}
    if baseline:
        old = [
            x
            for f in sorted((root / "frame1").glob("*.json"))
            for x in json.loads(f.read_text())["studies"]
        ]
        extra = [
            json.loads(f.read_text()) for f in (root / "channels").glob("NCT*.json")
        ]
        result["changes"] = changes(old, new)
        pubs.update(fetch_publications(extra, root / "channel-extra"))
        result["prior"] = analyse(list(frozen(old, new, extra)), pubs)
    return result


if __name__ == "__main__":
    print(
        json.dumps(
            replay(Path(sys.argv[1]), "--baseline" in sys.argv[2:]),
            sort_keys=True,
            indent=2,
        )
    )

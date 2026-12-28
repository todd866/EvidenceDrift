"""Swap archived predictors and outcome editions independently.

Records here measure what two editions of a registry contain. They do
not measure whether a study is reliable or when a reader first knew.
"""

import json
from datetime import timedelta
from pathlib import Path

from .retraction_history import editions

CONCERN = "Expression of concern"
CORRECTION = "Correction"


def warning_set(file, kind, cutoff, lookback):
    if kind not in (CONCERN, CORRECTION) or cutoff > file.day:
        raise ValueError("invalid warning or cutoff")
    if lookback is not None and (type(lookback) is not int or lookback <= 0):
        raise ValueError("expected positive lookback in days or None")
    return {
        doi
        for nature, when, doi, _, _ in file.warnings
        if nature == kind
        and doi
        and when <= cutoff
        and (lookback is None or (cutoff - when).days < lookback)
    }


def trial(initial, followup, latest, *, kind=CONCERN, lookback=365):
    """One year of outcomes, with either rolling or all-past warnings."""
    t, h = initial.day, followup.day
    if h - t != timedelta(days=365) or latest.day <= h:
        raise ValueError("expected one year follow-up then a later edition")
    old = warning_set(initial, kind, t, lookback)
    new = warning_set(latest, kind, t, lookback)
    prior_old = initial.eligible(t)
    prior_new = latest.eligible(t)
    y0 = followup.eligible(h) - followup.eligible(t)
    y1 = latest.eligible(h) - prior_new

    def count(keys):
        return {
            "warnings": len(keys),
            "horizon": len(keys & y0),
            "latest": len(keys & y1),
            "outcome_added": len(keys & (y1 - y0)),
            "outcome_lost": len(keys & (y0 - y1)),
        }

    def compare(a, b):
        return {
            "archive": count(a),
            "reconstructed": count(b),
            "shared": count(a & b),
            "gained": count(b - a),
            "lost": count(a - b),
        }

    gained = (new - prior_new) - (old - prior_old)
    ids = {rid for nature, _, _, rid, _ in initial.warnings if nature == kind}
    pmids = {p for nature, _, _, _, p in initial.warnings if nature == kind and p}
    matched = {
        doi
        for nature, when, doi, rid, p in latest.warnings
        if nature == kind
        and doi in gained
        and when <= t
        and (lookback is None or (t - when).days < lookback)
        and (rid in ids or p in pmids)
    }
    already = {
        doi
        for nature, _, doi, _, _ in initial.warnings
        if nature == kind and doi in gained
    }
    excluded = prior_old | prior_new
    return {
        "cutoff": t.isoformat(),
        "horizon": h.isoformat(),
        "latest": latest.day.isoformat(),
        "kind": kind,
        "days": lookback,
        "as_recorded": compare(old - prior_old, new - prior_new),
        "common_eligibility": compare(old - excluded, new - excluded),
        "gained_same_record_or_pmid": count(matched),
        "gained_same_doi_any_date": count(already),
        "gained_no_key_match": count(gained - matched - already),
    }


def panel(archives):
    table = {}
    for a in archives:
        if a.day in table:
            raise ValueError("duplicate edition")
        table[a.day] = a
    if not table:
        raise ValueError("no editions supplied")
    end = max(table)
    return [
        trial(
            table[t],
            table[t + timedelta(days=365)],
            table[end],
            kind=kind,
            lookback=days,
        )
        for t in sorted(table)
        if t + timedelta(days=365) in table and t + timedelta(days=365) < end
        for kind in (CONCERN, CORRECTION)
        for days in (365, None)
    ]


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    print(json.dumps(panel(editions(parser.parse_args().folder)), indent=2))

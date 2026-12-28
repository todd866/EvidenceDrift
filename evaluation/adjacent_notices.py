"""Verify selected transitions between consecutive archive revisions.

The manifest stores commit, first parent, commit timestamp, CSV checksum
and byte count. A parent-child pair is evidence for that transition only.
No assumption that a record can never disappear and return.
"""

import json
import re
from datetime import date, datetime
from hashlib import sha256
from io import StringIO
from pathlib import Path
from statistics import median

from .retraction_history import parse
from .warning_replay import CONCERN, warning_set

MANIFEST = Path(__file__).with_name("adjacent_revisions.txt")
T = date(2024, 12, 31)
H = date(2025, 12, 31)


def targets(file):
    if file.day != date(2026, 12, 24):
        raise ValueError("expected the final reference edition")
    return warning_set(file, CONCERN, T, 365) & (file.eligible(H) - file.eligible(T))


def select(file, focus):
    """Keep only the two notice types for the original DOI targets."""
    result = {k: [set(), set()] for k in focus}
    for kind, when, key, rid, _ in file.warnings:
        if key in focus and kind == CONCERN:
            result[key][0].add((rid, when))
    for k in focus & file.earliest.keys():
        result[k][1].update((rid, file.dates[rid]) for rid in file.records[k])
    return result


def transitions(final, observations):
    """Observations are (commit, parent, selected targets) triples."""
    sampled = {}
    parents = {}
    for rev, parent, panel in observations:
        if rev in sampled or rev == parent or panel.keys() != final.keys():
            raise ValueError("duplicate revision, self-parent or incomplete coverage")
        sampled[rev] = panel
        parents[rev] = parent
    together = set()
    exact = set()
    warning_alone = set()
    retraction_alone = set()
    checked = 0
    for rev, parent in parents.items():
        if parent not in sampled:
            continue
        checked += 1
        for k in final:
            if any(sampled[parent][k]):
                continue
            w, r = sampled[rev][k]
            if w and r:
                together.add(k)
                if sampled[rev][k] == final[k]:
                    exact.add(k)
            elif w:
                warning_alone.add(k)
            elif r:
                retraction_alone.add(k)
    if not checked:
        raise ValueError("no complete parent-child comparisons")
    gaps = []
    for key in together:
        warnings, retractions = final[key]
        if len(warnings) != 1 or len(retractions) != 1:
            raise ValueError("need unique dates in final paired cohort")
        gaps.append((next(iter(retractions))[1] - next(iter(warnings))[1]).days)
    return {
        "targets": len(final),
        "revisions": len(sampled),
        "adjacent_pairs": checked,
        "joint_addition": len(together),
        "joint_final_dates_gap_days": [min(gaps), median(gaps), max(gaps)]
        if gaps
        else [],
        "joint_exact_ids_and_dates": len(exact),
        "warning_alone": len(warning_alone),
        "retraction_alone": len(retraction_alone),
        "no_addition_observed": len(
            final.keys() - together - warning_alone - retraction_alone
        ),
    }


def read(folder, manifest=MANIFEST, *, focus=None):
    """Use a file named by revision for each daily CSV."""
    for line in Path(manifest).read_text().splitlines():
        rev, parent, stamp, digest, size = line.split()
        if not all(re.fullmatch(r"[a-f0-9]{40}", x) for x in (rev, parent)):
            raise ValueError("invalid commit")
        day = datetime.fromisoformat(stamp)
        if day.utcoffset() is None or day.utcoffset().total_seconds() != 0:
            raise ValueError("UTC commit timestamp required")
        b = (Path(folder) / (rev + ".csv")).read_bytes()
        if len(b) != int(size) or sha256(b).hexdigest() != digest:
            raise ValueError("wrong revision contents")
        yield (
            rev,
            parent,
            parse(day.date(), StringIO(b.decode("utf-8-sig"), newline=""), focus=focus),
        )


if __name__ == "__main__":
    import argparse

    from .retraction_history import editions

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("editions", type=Path)
    parser.add_argument("revisions", type=Path)
    args = parser.parse_args()
    last = next(f for f in editions(args.editions) if f.day == date(2026, 12, 24))
    cohort = targets(last)
    rows = (
        (rev, parent, select(f, cohort))
        for rev, parent, f in read(args.revisions, focus=cohort)
    )
    print(json.dumps(transitions(select(last, cohort), rows), indent=2))

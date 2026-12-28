"""Audit three published aggregate files identified in trial_checks.md.

The fixed-direction comparison retains the reported two-sided probabilities.
Requires openpyxl to read the two source workbooks. No network or local writes.
"""

import csv
import json
from collections import defaultdict
from hashlib import sha256
from io import BytesIO, StringIO
from pathlib import Path

from .direction import compare, peters_lower, peters_slope
from .trial_units import combine_doses, random_rr, support

SMART = "fede5c52f60fa428f3890c5fbd0e0ae5c751d388228091cbc1a50036ce9362ac"
COUNTS = "671f25e79979df3228dd4dba8d44e078b3e772af87c1bd261177ce337fb6e67e"
S3 = "1163cea60ec041ae68e791da2888fdbe1eb25971fcb91f9084cfcee75aab0488"


def source(path, digest):
    raw = Path(path).read_bytes()
    if sha256(raw).hexdigest() != digest:
        raise ValueError("unexpected source revision")
    return raw


def sheet(data, name, start, end=None):
    from openpyxl import load_workbook

    book = load_workbook(BytesIO(data), read_only=True)
    try:
        return list(book[name].iter_rows(min_row=start, max_row=end, values_only=True))
    finally:
        book.close()


def timing(rows):
    # Same outcome, counts, times, citation, subgroup, dose and treatment pair.
    by = defaultdict(list)
    for row in rows:
        if any(row[i] in (None, "") for i in (5, 6, 7, 8, 13, 30, 31)):
            continue
        key = (row[4], *row[5:11], row[13].strip(), *row[26:28], *row[29:32])
        by[key].append(row)
    return [
        {"ma": key[0], "studies": [r[12] for r in group]}
        for key, group in by.items()
        if {"Pro", "Retro"} <= {r[21] for r in group}
    ]


def agreement(a, b):
    n = len(a)
    disagree = sum(x != y for x, y in zip(a, b, strict=True))
    den = sum(a) * (n - sum(b)) + sum(b) * (n - sum(a))
    return {"disagree": disagree, "kappa": 1 - n * disagree / den if den else None}


def assess(groups, entries):
    flags, fixed, two, opposite, switches = [], [], [], [], []
    for i, (ma, row) in enumerate(zip(sorted(groups), entries, strict=True), 1):
        if str(row[0]).rstrip("*") != str(i):
            raise ValueError("unexpected Table S3 order")
        sign = peters_slope(groups[ma])
        result = compare(sign, row[2], row[7], "less", alpha=0.1)
        if result["near_cutoff"] or result["tail"] not in ("matches", "opposite"):
            raise ValueError(f"ambiguous result at {i}")
        if result["tail"] == "opposite":
            opposite.append(i)
        flags.append(result["reported_below"])
        fixed.append(result["expected_below"])
        two.append(row[2] < 0.1)
        if flags[-1] != fixed[-1]:
            switches.append(i)
    return {
        "total": len(two),
        "opposite": opposite,
        "switches": switches,
        "reported": sum(flags),
        "lower_tail": sum(fixed),
        "reported_vs_two": agreement(flags, two),
        "lower_vs_two": agreement(fixed, two),
    }


def cariprazine(frame):
    estimates = {}
    for ma in ("419", "420", "421", "422"):
        rows = [r for r in frame if r["maid"] == ma]
        if {r["srid"] for r in rows} != {"107"}:
            raise ValueError("unexpected review")
        original = [tuple(int(r[k]) for k in ("r1", "n1", "r2", "n2")) for r in rows]
        by_report = combine_doses(rows)
        estimates[ma] = {
            "rows": len(rows),
            "reports": len(by_report),
            "active": sum(r[1] for r in by_report),
            "control_rows": sum(r[3] for r in original),
            "control_once": sum(r[3] for r in by_report),
            "as_rows": peters_lower(original),
            "combined_exploratory": peters_lower(by_report),
        }
        if ma in ("419", "421"):
            estimates[ma]["rr_and_interval"] = random_rr(by_report)
    return estimates


def check(workbook, counts, supplement):
    repeated = timing(sheet(source(workbook, SMART), "Sheet1", 2))
    groups = defaultdict(list)
    excluded = set()
    frame = list(csv.DictReader(StringIO(source(counts, COUNTS).decode("utf-8-sig"))))
    for row in frame:
        a, n, b, m = (int(row[k]) for k in ("r1", "n1", "r2", "n2"))
        if a > n or b > m or a + b == n + m:
            excluded.add(int(row["studyid"]))
            continue
        groups[int(row["maid"])].append((a, n, b, m))
    if excluded != {2937, 4227, 6536, 7646} or len(groups) != 277:
        raise ValueError("unexpected analysis frame")
    report = assess(groups, sheet(source(supplement, S3), "Table S3", 4, 280))
    screens = {}
    for mode in ("complete", "as_recorded", "id"):
        result = support(frame, mode)
        result.pop("counts")
        screens[mode] = result
    return {
        "timing_candidates": repeated,
        "peters": report,
        "support": screens,
        "cariprazine": cariprazine(frame),
    }


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description=__doc__)
    for label in ("workbook", "counts", "supplement"):
        parser.add_argument(label, type=Path)
    print(json.dumps(check(**vars(parser.parse_args())), indent=2))

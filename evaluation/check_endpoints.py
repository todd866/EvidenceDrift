"""Replay three endpoint and arm checks from the public, aggregate source files."""

import csv
from collections import defaultdict
from io import StringIO

from .check_direction import COUNTS, S3, SMART, assess, sheet, source
from .direction import peters_lower
from .dose_partitions import layout_counts
from .endpoint_audit import definitions, mh_ratio, rr_interval, severity_bounds
from .grade_pairs import screen, summary
from .trial_units import combine_doses

PAIRED = "fbcb3fe1cad01101c35f443ab9ff3ecafe52af63a2df1b38591f62194ff6af4a"


def cells(row):
    return tuple(int(row[k]) for k in ("r1", "n1", "r2", "n2"))


def group_arms(data):
    by = defaultdict(list)
    for r in data:
        by[r["Citation"]].append(cells(r))
    return list(by.values())


def trial_layouts(data):
    return layout_counts(group_arms(data))


def glucose(data):
    # Overall population columns in RECORD-1 Table 2 (PMC3012894).
    others = [cells(x) for x in data if x["studyid"] != "1143"]
    original = [cells(x) for x in data if x["studyid"] == "1143"]
    if original != [(44, 274, 137, 137)] or len(others) != 9:
        raise ValueError("unexpected high-grade input")
    scenarios = {
        "reported_rows": original[0],
        "previous_workbook": (44, 274, 1, 137),
        "trial_counts": (43, 274, 2, 137),
    }
    return {
        **{k: peters_lower([*others, row]) for k, row in scenarios.items()},
        "common_rr": {k: mh_ratio([*others, row]) for k, row in scenarios.items()},
        "possible_rr_range": [
            mh_ratio([*others, row]) for row in [(0, 274, 34, 137), (157, 274, 0, 137)]
        ],
        "nested": severity_bounds(others, (157, 274, 34, 137)),
    }


def akathisia(rows):
    # The primary safety tables give numbers in dose order, followed here by placebo.
    events = (13, 14, 11)
    scale = (16, 22, 19)
    out = []
    for i, (r, n) in enumerate(zip(rows, (145, 146, 147), strict=True)):
        counts = cells(r)
        sources = {"event": (events[i], n, 7, 151), "scale": (scale[i], n, 12, 151)}
        out.append(
            {
                "study": r["studyid"],
                **definitions(counts, sources),
                "intervals": {
                    k: rr_interval(v) for k, v in {**sources, "file": counts}.items()
                },
            }
        )
    return out


def impact(by_ma, entries, replacement):
    groups = defaultdict(list)
    for ma, rows in by_ma.items():
        for row in rows:
            a, n, b, m = cells(row)
            if a <= n and b <= m and a + b < n + m:
                groups[int(ma)].append((a, n, b, m))
    base = assess(groups, entries)
    selection = {
        k for k in groups if {r["srid"] for r in by_ma[str(k)]} in ({"107"}, {"50"})
    }
    indices = {ma: i for i, ma in enumerate(sorted(groups), 1)}
    if selection != set(range(205, 212)) | set(range(419, 423)) or indices[78] != 39:
        raise ValueError("unexpected review or table index")
    for ma in selection | {78}:
        if abs(peters_lower(groups[ma]) - entries[indices[ma] - 1][7]) > 1e-10:
            raise ValueError("Table S3 mismatch")
    removed = sum(entries[indices[k] - 1][7] < 0.1 for k in selection)
    change = int(entries[38][7] < 0.1) - int(replacement < 0.1)
    kept = base["total"] - len(selection)
    return {
        "original": [base["reported"], base["total"]],
        "glucose_only": [base["reported"] - change, base["total"]],
        "two_reviews_excluded": [base["reported"] - removed, kept],
        "both": [base["reported"] - change - removed, kept],
        "both_and_fixed_tail": [base["lower_tail"] - change - removed, kept],
    }


def check(workbook, counts, paired, supplement, *, simulate=False):
    frame = list(csv.DictReader(StringIO(source(counts, COUNTS).decode("utf-8-sig"))))
    by_id = {r["studyid"]: r for r in frame}
    by_ma = defaultdict(list)
    for r in frame:
        by_ma[r["maid"]].append(r)
    earlier = sheet(source(paired, PAIRED), "288 MAs for impacts", 2)
    smart = sheet(source(workbook, SMART), "Sheet1", 2)
    for r in frame:
        x = smart[int(r["studyid"]) - 1]
        if (str(x[12]), str(x[4]), *x[5:9]) != (r["studyid"], r["maid"], *cells(r)):
            raise ValueError("workbook and CSV disagree")
    dose_rows = [by_id[str(i)] for i in (6879, 6880, 6881)]
    if (
        earlier[2514 - 2][3:11] != (38, 438, 12, 151, 57, 438, 12, 151)
        or earlier[384 - 2][3:11] != (44, 274, 1, 137, 44, 274, 1, 137)
        or combine_doses(dose_rows) != [(38, 438, 12, 151)]
    ):
        raise ValueError("paired source or trial assignment changed")
    # Combine shared control groups before discarding a dose with events in everyone.
    # Figure 3 groups 2936–2938 despite a 0 vs 8 difference in t1. Rebuild
    # those printed counts only. Do not impute follow-up or pool other MAs.
    lung = defaultdict(list)
    for row in by_ma["205"]:
        lung[row["Registration number"]].append(cells(row))
    asthma = []
    for arms in lung.values():
        if len({arm[2:] for arm in arms}) != 1:
            raise ValueError("inconsistent comparator")
        asthma.append((sum(x[0] for x in arms), sum(x[1] for x in arms), *arms[0][2:]))
    if asthma != [
        (574, 797, 311, 407),
        (44, 106, 49, 105),
        (642, 866, 342, 440),
        (11, 17, 10, 10),
        (104, 145, 62, 75),
        (73, 77, 25, 26),
    ]:
        raise ValueError("asthma figure mismatch")
    result = {
        "severity_screen": summary(screen(smart)),
        "akathisia": akathisia(dose_rows),
        "glucose": glucose(by_ma["78"]),
        "discontinuation_layouts": trial_layouts(by_ma["419"]),
        "asthma_combined": peters_lower(asthma),
        "asthma_combined_counts": [sum(t) for t in zip(*asthma, strict=True)],
        "thyroid_layouts": trial_layouts(by_ma["561"]),
    }
    result["peters_flags"] = impact(
        by_ma,
        sheet(source(supplement, S3), "Table S3", 4, 280),
        result["glucose"]["trial_counts"],
    )
    if simulate:
        from .shared_control import run

        result["simulation"] = run(group_arms(by_ma["419"]))
    return result


if __name__ == "__main__":
    import argparse
    import json
    from pathlib import Path

    parser = argparse.ArgumentParser(description=__doc__)
    for label in ("workbook", "counts", "paired", "supplement"):
        parser.add_argument(label, type=Path)
    parser.add_argument("--simulate", action="store_true")
    print(json.dumps(check(**vars(parser.parse_args())), indent=2))

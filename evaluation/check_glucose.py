"""Rebuild glucose grade pairs in two workbooks, the later CSV and Table S3.

This is a sensitivity analysis of reuse. See glucose.md for source tables
and assumptions. Differences in endpoints preclude a clinical estimate.
"""

import csv
from io import StringIO
from itertools import product

from .check_direction import COUNTS, S3, SMART, sheet, source
from .check_endpoints import PAIRED, cells
from .direction import peters_lower
from .endpoint_audit import mh_ratio
from .paired_measures import (
    compare_measures,
    grouped_grades,
    percent_signature,
    printed,
)

# Keys are any-grade study IDs. MA 78 IDs are 25 greater.
REG = (
    "01007942",
    "00107016",
    "00065468",
    "00466102",
    "00410124",
    "00412061",
    "00631371",
    "00083993",
    "00510068",
    "00863655",
    "01035229",
)
IDS = tuple(range(1114, 1125))


def extract(smart, paired, frame):
    """Validate the registration and arms before using the local row mapping."""
    found = {}
    for row in frame:
        if row["maid"] not in ("75", "78"):
            continue
        idx = int(row["studyid"])
        if idx in found:
            raise ValueError("duplicate glucose comparison")
        base = idx if row["maid"] == "75" else idx - 25
        if base not in IDS or row["Registration number"] != "NCT" + REG[base - 1114]:
            raise ValueError("unexpected trial mapping")
        found[idx] = cells(row)
    if set(found) != set(IDS) | {i + 25 for i in IDS if i != 1117}:
        raise ValueError("unexpected trial coverage")
    for i in IDS:
        for offset, ma in ((0, 75), (25, 78)):
            sid = i + offset
            row = smart[sid - 1]
            if (row[12], row[4], row[16]) != (sid, ma, "NCT" + REG[i - 1114]):
                raise ValueError("workbook mapping")
            if tuple(row[5:9]) != found.get(sid, (0, 18, 0, 21)):
                raise ValueError("unexpected workbook cells")
            # The 2022 sheet has no NCT numbers. Link by outcome, order and both arm sizes.
            old = paired[355 + i - 1114 + offset - 2]
            if (old[0], old[2], old[4], old[6]) != (19, ma, row[6], row[8]):
                raise ValueError("paired workbook mapping")
            expected = (44, 274, 1, 137) if sid == 1143 else tuple(row[5:9])
            if old[3:7] != expected:
                raise ValueError("unexpected version difference")
    if paired[357 - 2][7:11] != (35, 208, 22, 200):
        raise ValueError("unexpected original combination counts")
    for sid, earlier, values in (
        (1108, 349, (26, 208, 4, 200)),
        (1133, 374, (2, 208, 0, 200)),
    ):
        if smart[sid - 1][5:9] != values or paired[earlier - 2][3:7] != values:
            raise ValueError("cholesterol control changed")
    if any(smart[sid - 1][5:9] != (56, 208, 40, 200) for sid in (8098, 8099)):
        raise ValueError("diarrhoea comparison changed")
    for sid, percentages in (
        (1108, (26, 4)),
        (1116, (17, 11)),
        (1133, (2, 0)),
        (1141, (6, 2)),
        (8098, (27, 20)),
        (8099, (27, 20)),
    ):
        expected = ("percent_only", "ambiguous" if sid == 1133 else "percent_only")
        if sid in (8098, 8099):
            expected = ("count", "count")
        if percent_signature(smart[sid - 1][5:9], percentages) != expected:
            raise ValueError("unexpected count and percentage relationship")
    return {i: found[i] for i in IDS}, {i: found[i + 25] for i in IDS if i != 1117}


def evidence():
    """Paired (any arm counts, severe arm counts) options for changed rows."""
    active = grouped_grades(482, 14, (4, 5, 5, "<1"))
    placebo = grouped_grades(238, 2, ("<1", "<1", "<1", 0))
    return {
        1116: [((35, 22), (12, 3)), ((53, 22), (22, 3))],
        1118: [((157, 34), (43, 2))],
        1119: [((26, 4), (11, 1))],
        1121: [((72, 26), (20, 5))],
        1122: [((27, 9), (11, 4))],
        1123: [((a, b), (c, d)) for (a, c), (b, d) in product(active, placebo)],
        1124: [((20, 3), (13, 3))],
    }


def replace(row, pair):
    _, n, _, m = row
    return pair[0], n, pair[1], m


def layouts(tables, grade, *, partial=False):
    """Enumerate unique layouts within one grade. Do not multiply margins."""
    if grade not in (0, 1):
        raise ValueError("unknown grade")
    candidates = evidence()
    slots = []
    for key, alternatives in candidates.items():
        old = tables[key]
        changed = {replace(old, entry[grade]) for entry in alternatives}
        if partial:
            changed.add(old)
        slots.append(sorted(changed))
    for choice in product(*slots):
        yield tables | dict(zip(candidates, choice, strict=True))


def measure(rows):
    data = list(rows.values())
    return mh_ratio(data), peters_lower(data)


def envelope(layouts_):
    pairs = [measure(rows) for rows in layouts_]
    rr, p = zip(*pairs, strict=True)
    return {
        "layouts": len(rr),
        "rr": [min(rr), max(rr)],
        "p": [min(p), max(p)],
        "flags": sum(x < 0.10 for x in p),
    }


def stress(broad, severe):
    result = {"released_any": measure(broad), "released_severe": measure(severe)}
    for name, rows, index in (("any", broad, 0), ("severe", severe, 1)):
        result[name] = envelope(layouts(rows, index))
        result[name + "_without_unverified"] = envelope(
            {k: v for k, v in x.items() if k != 1114} for x in layouts(rows, index)
        )
    for use_source in (False, True):
        result["record_trial" if use_source else "record_released"] = envelope(
            r
            for r in layouts(severe, 1, partial=True)
            if (r[1118] != severe[1118]) == use_source
        )
    return result


def projections():
    def from_percent(a, b):
        return [(x, 482, y, 238) for x, y in product(printed(482, a), printed(238, b))]

    return {
        "arcc": compare_measures([(53, 208, 22, 200)], [(186, 208, 128, 200)]),
        "bolero2": compare_measures(from_percent(14, 2), from_percent(69, 44)),
    }


def check(workbook, counts, paired, supplement, *, profile=False):
    frame = list(csv.DictReader(StringIO(source(counts, COUNTS).decode("utf-8-sig"))))
    broad, severe = extract(
        sheet(source(workbook, SMART), "Sheet1", 2),
        sheet(source(paired, PAIRED), "288 MAs for impacts", 2),
        frame,
    )
    s3 = sheet(source(supplement, S3), "Table S3", 41, 42)
    for idx, row, values in zip((38, 39), s3, (broad, severe), strict=True):
        if (
            str(row[0]).rstrip("*") != str(idx)
            or abs(measure(values)[1] - row[7]) > 1e-10
        ):
            raise ValueError("Table S3 alignment")
    result = {"glucose": stress(broad, severe), "projections": projections()}
    if profile:
        from .unverified_arm import unresolved

        result["unverified"] = unresolved(severe)
    return result


if __name__ == "__main__":
    import argparse
    import json
    from pathlib import Path

    parser = argparse.ArgumentParser(description=__doc__)
    for label in ("workbook", "counts", "paired", "supplement"):
        parser.add_argument(label, type=Path)
    parser.add_argument("--profile", action="store_true")
    print(json.dumps(check(**vars(parser.parse_args())), indent=2))

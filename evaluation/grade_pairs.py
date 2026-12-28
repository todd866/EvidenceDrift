"""Screen the SMART worksheet for counts incompatible with nested severity.

Only an exact match after removing specified prefixes is a candidate. A
plain outcome name need not include all grades. Keep this stratum separate.
"""

import re
from collections import defaultdict

# SRID, denominators, times, citation, registry, subgroup, subgroup number,
# dose, treatments, analysis population and age class.
KEY = (0, 6, 8, 9, 10, 13, 16, 26, 27, 29, 30, 31, 33, 34)


def label(raw):
    name = " ".join(raw.casefold().split())
    for kind, prefix in (
        ("explicit", r"(?:all|any)[ -]grade "),
        ("severe", r"(?:high[ -]grade|grade 3(?:-[45]| or above)) "),
    ):
        match = re.match(prefix, name)
        if match:
            return kind, re.sub(r" \(3 or above\)$", "", name[match.end() :])
    return "plain", name


def screen(rows):
    groups = defaultdict(lambda: defaultdict(list))
    for r in rows:
        if not r[1] or not re.fullmatch(r"NCT[0-9]{8}", str(r[16])):
            continue
        if any(r[k] in ("", None, "NA") for k in KEY):
            continue
        if not all(type(x) is int for x in r[5:9]) or not (
            0 <= r[5] <= r[6] and 0 <= r[7] <= r[8] and min(r[6], r[8]) > 0
        ):
            continue
        kind, base = label(r[1])
        groups[base, tuple(r[k] for k in KEY)][kind].append(r)
    out = []
    for group in groups.values():
        if (
            len(group["severe"]) != 1
            or len(group["explicit"]) + len(group["plain"]) != 1
        ):
            continue
        kind = "explicit" if group["explicit"] else "plain"
        low, high = group[kind][0], group["severe"][0]
        out.append(
            {
                "label": kind,
                "review": low[0],
                "broad_ma": low[4],
                "severe_ma": high[4],
                "broad": low[12],
                "severe": high[12],
                "exceeds_active": int(high[5] > low[5]),
                "exceeds_control": int(high[7] > low[7]),
            }
        )
    return out


def summary(pairs):
    result = {}
    for kind in ("explicit", "plain"):
        subset = [r for r in pairs if r["label"] == kind]
        hits = [r for r in subset if r["exceeds_active"] or r["exceeds_control"]]
        result[kind] = {
            "pairs": len(subset),
            "reviews": len({r["review"] for r in subset}),
            "candidates": len(hits),
            "candidate_reviews": len({r["review"] for r in hits}),
        }
    return result

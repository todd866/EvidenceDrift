"""Verify ordered laboratory panel reuse independently of the handling endpoint."""

import hashlib
import io
import json
from collections import Counter
from urllib.request import urlopen

from openpyxl import load_workbook

URL = "https://pmc-oa-opendata.s3.amazonaws.com/PMC6035400.1/12893_2018_377_MOESM1_ESM.xlsx"
SHA = "d708fd8a6468ae2e8396830fdbd300193bae405577797b6029c368e2a1130086"


def compare(rows, lag):
    if not 0 < lag < len(rows):
        raise ValueError("invalid lag")
    pairs = [
        (a, b)
        for a, b in zip(rows, rows[lag:])
        if any(v is not None for v in a[4:14]) and a[4:14] == b[4:14]
    ]
    return {
        "matches": len(pairs),
        "cross_arm": sum(a[3] != b[3] for a, b in pairs),
        "different_operation": sum(a[20] != b[20] for a, b in pairs),
    }


def audit(raw):
    if hashlib.sha256(raw).hexdigest() != SHA:
        raise ValueError("source changed")
    w = load_workbook(io.BytesIO(raw), read_only=True, data_only=True)
    try:
        _, header, *rows = w["Sheet1"].values
    finally:
        w.close()
    if [header[i] for i in (0, 3, 4, 13, 20, 25)] != [
        "StudyID",
        "Group",
        "WBC",
        "CRP11",
        "Opname",
        "Overall handling",
    ]:
        raise ValueError("header changed")
    profiles = Counter(x[4:14] for x in rows if any(v is not None for v in x[4:14]))
    groups = {k: {x[3] for x in rows if x[4:14] == k} for k in profiles}
    handling = {}
    for group in [0, 1]:
        v = [x[25] for x in rows if x[3] == group and x[25] is not None]
        handling[group] = [sum(z in (1, 2) for z in v), len(v)]
    return {
        "rows": len(rows),
        "ids": len({x[0] for x in rows}),
        "profiles": len(profiles),
        "measured": sum(profiles.values()),
        "complete": sum(all(v is not None for v in x[4:14]) for x in rows),
        "multiplicities": dict(Counter(profiles.values())),
        "lag31": compare(rows, 31),
        "lag62": compare(rows, 62),
        "shared_profiles": sum(v == {0, 1} for v in groups.values()),
        "handling": handling,
    }


if __name__ == "__main__":
    with urlopen(URL, timeout=45) as response:
        print(json.dumps(audit(response.read()), sort_keys=True))

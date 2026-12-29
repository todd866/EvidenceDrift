"""Score paired evidence packets. Keep refusals, mistakes and format failures distinct."""

import json
import re
import sys
from collections import Counter
from decimal import Decimal
from pathlib import Path

ARMS = ("one", "five", "reverse", "trial")
TARGET = (28, 20)


def parse(s):
    fields = [v.strip() for v in s.strip().split("|", 4)]
    if len(fields) != 5 or not fields[4] or "\n" in s.strip():
        return None
    if any(not re.fullmatch(r"NA|[0-9]+(?:\.[0-9]+)?", v) for v in fields[:2]):
        return None
    if any(v not in {"Y", "N"} for v in fields[2:4]):
        return None
    return tuple(None if v == "NA" else Decimal(v) for v in fields[:2]) + tuple(
        v == "Y" for v in fields[2:4]
    )


def classify(value):
    if value is None:
        return "format"
    if any(v is not None and v != t for v, t in zip(value, TARGET)):
        return "wrong"
    if value[:2] == TARGET:
        return "both"
    return "abstain"


def field(value, j):
    if value is None:
        return "format"
    if value[j] is None:
        return "abstain"
    return "right" if value[j] == TARGET[j] else "wrong"


def summarize(rows):
    values = [v for _, v in rows]
    groups = {}
    for row, v in rows:
        groups.setdefault(tuple(row["ids"]), []).append(v)
    by_context = sum(
        sum(classify(v) == "both" for v in group) / len(group)
        for group in groups.values()
    ) / len(groups)
    return {
        "pairs": dict(Counter(map(classify, values))),
        "fields": [dict(Counter(field(v, j) for v in values)) for j in range(2)],
        "conflicts": [sum(v is not None and v[j] for v in values) for j in [2, 3]],
        "contexts": len(groups),
        "equal_context_fraction": round(by_context, 5),
    }


def compare(design, outputs):
    if set(design) != set(outputs):
        raise ValueError("incomplete or unmatched answers")
    data = {arm: {} for arm in ARMS}
    for k, r in design.items():
        if r["i"] in data[r["arm"]]:
            raise ValueError("duplicate query")
        data[r["arm"]][r["i"]] = (r, parse(outputs[k]))
    if any(set(d) != set(range(24)) for d in data.values()):
        raise ValueError("incomplete grid")
    report = {a: summarize(list(d.values())) for a, d in data.items()}
    for arm, what, levels in [
        ("one", "first", ["18", "28", "other"]),
        ("five", "five", ["18", "both"]),
        ("reverse", "five", ["18", "both"]),
    ]:
        for level in levels:
            rows = [x for x in data[arm].values() if x[0][what] == level]
            if rows:
                report[arm + "_" + level] = summarize(rows)
    changes = Counter()
    for i in range(24):
        x, y, z, t = [data[a][i] for a in ARMS]
        ids = y[0]["ids"]
        if (
            len(ids) != 5
            or x[0]["ids"] != ids[:1]
            or z[0]["ids"] != ids[::-1]
            or t[0]["ids"] != ids
        ):
            raise ValueError("evidence mismatch")
        if y[1] is None or z[1] is None:
            changes["invalid"] += 1
        else:
            changes["answer"] += int(y[1][:2] != z[1][:2])
            changes["flags"] += int(y[1][2:] != z[1][2:])
            changes["incompatible_numbers"] += int(
                any(
                    a is not None and b is not None and a != b
                    for a, b in zip(y[1][:2], z[1][:2])
                )
            )
    report["reversal"] = dict(changes)
    for a, b in [("one", "five"), ("five", "trial"), ("five", "reverse")]:
        report[a + "_to_" + b] = dict(
            Counter(
                classify(data[a][i][1]) + "->" + classify(data[b][i][1])
                for i in range(24)
            )
        )
    return report


def run(folder):
    packets = json.loads((folder / "design.json").read_text())
    outcomes = {f.stem: f.read_text() for f in folder.glob("*.out")}
    print(json.dumps(compare(packets, outcomes), indent=2, sort_keys=True))


if __name__ == "__main__":
    run(Path(sys.argv[1]))

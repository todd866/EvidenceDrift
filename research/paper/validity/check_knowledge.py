"""Check numerical transcription against cached MED abstracts, plus probe scoring."""

import json
import re
import sys
from collections import Counter
from pathlib import Path

from knowledge import read


def verify(t):
    seeds = {r["id"]: r for r in json.loads((t / "icu-version-seeds.json").read_text())}
    for q in read("claims"):
        for i, key in enumerate(("first", "second"), 1):
            p = q[key]
            v = seeds.get(p) or json.loads(
                (t / "independent/abstracts" / f"{p}.json").read_text()
            )
            if v["id"] != p or v["doi"].split(".")[2].lower() != q["family"].lower():
                raise ValueError((p, v["doi"]))
            pt, lo, hi = [
                re.escape(f"{int(q[k + str(i)]) / 100:.2f}")
                for k in ("point", "lo", "hi")
            ]
            if not re.search(
                rf"(?<![0-9.]){pt}[^0-9]{{1,32}}95%[^0-9]{{1,32}}{lo} to {hi}(?![0-9])",
                v["abstractText"],
            ):
                raise ValueError((p, q["id"]))
    print("Matched the printed triples for", len(read("claims")), "edition pairs")
    conflicts = {
        (r["paper"], r["ref"])
        for r in read("calendar_eligible")
        if r["status"] != "agree"
    }
    answers = read("edition_answers")
    if len(conflicts) != len(answers) or conflicts != {
        (r["paper"], r["ref"]) for r in answers
    }:
        raise ValueError("probe coverage")
    for mode in ("context", "citation"):
        counts = Counter()
        for r in answers:
            if r[mode] not in ("A", "B", "U") or {r["A"], r["B"]} != {"doi", "pmid"}:
                raise ValueError(r)
            counts[r["gold"], r.get(r[mode], "U")] += 1
        print(mode, counts)


if __name__ == "__main__":
    verify(Path(sys.argv[1]))

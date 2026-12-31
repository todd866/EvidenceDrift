"""Topic-selected sensitivity analysis, including articles missing from the reverse citation index."""

import json
import sys
from collections import Counter
from pathlib import Path

from edition_routes import NEW, OLD, TARGET, load
from evaluation.citation_paths import labels
from evaluation.edition_join import catalogue, check
from icu_network import read

QUERY = "SRC:MED AND TITLE:procalcitonin AND TITLE_ABS:antibiotic* AND FIRST_PDATE:[2018-01-01 TO 2026-12-28] AND IN_PMC:Y"


def topic(folder):
    lookup = catalogue(load(folder / "icu-catalog.json").values())
    discovery = {
        r["id"]
        for name in [
            f"ver-{OLD}",
            f"ver-{NEW}",
            *(f"icu-ref{k}" for k in range(43, 53)),
        ]
        for r in load(folder / (name + ".json"))
        if r["source"] == "MED"
    }
    rows = load(folder / "topic-347.json")
    assert len(rows) == len({r["id"] for r in rows}) == 347
    matched = Counter()
    for r in rows:
        if r["source"] != "MED" or not r.get("pmcid"):
            matched["missing identifiers"] += 1
            continue
        try:
            a = read(folder, r)
        except FileNotFoundError:
            matched["missing XML"] += 1
            continue
        matched["available"] += 1
        for anchor, ref in labels(a).items():
            info = check(ref, lookup)
            if not info or info.get("doi") != TARGET or info["years"] != ["2017"]:
                continue
            ids = info["resolved"]
            if ids.get("doi") != NEW:
                raise ValueError("missing edition")
            prefix = (
                a.findtext('./front/article-meta/article-id[@pub-id-type="doi"]') or ""
            ).split("/")[0]
            yield {
                "pmid": r["id"],
                "prefix": prefix,
                "anchor": anchor,
                "identifiers": ids,
                "status": info["status"],
                "seen": r["id"] in discovery,
            }
    print(matched)


if __name__ == "__main__":
    result = list(topic(Path(sys.argv[1])))
    print(
        len(result),
        len({r["pmid"] for r in result}),
        Counter((r["prefix"] == "10.3390", r["status"], r["seen"]) for r in result),
    )
    if len(sys.argv) > 2:
        Path(sys.argv[2]).write_text(
            json.dumps(result, sort_keys=True, indent=2) + "\n"
        )

"""Audit DOI routing on the union of two citation frames. Aggregate metadata only."""

import json
import sys
from collections import Counter
from pathlib import Path

from evaluation.citation_paths import labels
from evaluation.edition_join import catalogue, check
from icu_network import read


def records(folder):
    more = json.loads((folder / "icu-more.json").read_text())
    records = {}
    flags = {}
    for name in [
        *(f"icu-ref{k}" for k in range(43, 53)),
        "ver-22972110",
        "ver-29025194",
    ]:
        batch = json.loads((folder / (name + ".json")).read_text())
        if len(batch) >= 1000:
            raise ValueError("pagination needed")
        for r in batch:
            key = r["source"] + ":" + r["id"]
            flags.setdefault(key, set()).add(
                "icu" if name.startswith("icu") else "versions"
            )
            if key not in records or r.get("pmcid"):
                records[key] = more.get(r["id"], r) if r["source"] == "MED" else r
    for key, r in records.items():
        frame = "+".join(sorted(flags[key]))
        if r["source"] != "MED" or not r.get("pmcid"):
            yield key, frame, "no join", None
            continue
        try:
            root = read(folder, r)
        except FileNotFoundError:
            yield key, frame, "unavailable", None
            continue
        yield key, frame, "matched", root


def main(folder):
    cat = json.loads((folder / "icu-catalog.json").read_text())
    lookup = catalogue(cat.values())
    coverage = Counter()
    totals = Counter()
    subset = Counter()
    refs = 0
    articles = set()
    conflicts = set()
    for key, frame, state, root in records(folder):
        coverage[frame, state] += 1
        if root is None:
            continue
        entries = labels(root)
        refs += len(entries)
        for rid, ref in entries.items():
            item = check(ref, lookup)
            if item is None:
                continue
            articles.add(key)
            totals[item["status"]] += 1
            if "cd007498" in item.get("doi", ""):
                subset[item["status"]] += 1
            if item["status"] == "conflict":
                conflicts.add(key)
                print(key, rid, item)
    print(coverage)
    print(
        "refs",
        refs,
        "articles with CD",
        len(articles),
        "all",
        totals,
        "with conflict",
        len(conflicts),
        "CD007498",
        subset,
    )


if __name__ == "__main__":
    main(Path(sys.argv[1]))

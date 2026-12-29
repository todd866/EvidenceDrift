"""Join paper-level signals without conflating a citation with using evidence."""

import csv
import json
import sys
from collections import defaultdict
from pathlib import Path

from evaluation.notice_links import doi
from evaluation.review_frame import extract


def matrix(items, graphs, notices):
    groups = defaultdict(set)
    bydoi = defaultdict(set)
    for r in items:
        k = r["id"]
        if k in groups["frame"]:
            raise ValueError("repeated PMID")
        groups["frame"].add(k)
        if r.get("doi"):
            try:
                bydoi[doi(r["doi"])].add(k)
            except ValueError:
                groups["bad DOI"].add(k)
        hits = extract(r)
        if hits:
            groups["parsed"].add(k)
        if any(h["p"] for h in hits):
            groups["paired"].add(k)
        flags = {t for h in hits for t in h["flags"]}
        if flags:
            groups["any flag"].add(k)
        if flags & {"above", "below", "reversed"}:
            groups["order"].add(k)
        if flags & {"inside_significant", "outside_nonsignificant"}:
            groups["null"].add(k)
    frame = groups["frame"]
    for name, graph in graphs.items():
        groups[name + " source"] = frame & set(graph)
        cited = defaultdict(set)
        for seed, links in graph.items():
            for target in links:
                if str(target) in frame and str(target) != seed:
                    cited[str(target)].add(seed)
        groups[name + " citing"] = set(cited)
        groups[name + " citing several"] = {k for k, v in cited.items() if len(v) > 1}
    for row in notices:
        pmid = row["OriginalPaperPubMedID"].strip()
        try:
            links = bydoi.get(doi(row["OriginalPaperDOI"]), set())
        except ValueError:
            links = set()
        match = frame & {pmid}
        if not (match or links):
            continue
        if (links and pmid.isdigit() and int(pmid) > 0 and {pmid} != links) or len(
            links
        ) > 1:
            groups["ambiguous"].update(match | links)
            continue
        groups[row["RetractionNature"]].update(match | links)
    return groups


def tabulate(groups):
    return {
        name: {
            col: len(ids & groups.get(col, set()))
            for col in ["frame", "parsed", "paired", "any flag", "order", "null"]
        }
        for name, ids in sorted(groups.items())
    }


if __name__ == "__main__":
    from evaluation.review_frame import reconcile

    root, duped, retracted, archive = map(Path, sys.argv[1:])
    graphs = {
        "Duped": json.loads(duped.read_text()),
        "retracted": json.loads(retracted.read_text()),
    }
    with archive.open(encoding="utf-8-sig", newline="") as f:
        print(
            json.dumps(
                tabulate(matrix(reconcile(root), graphs, csv.DictReader(f))), indent=2
            )
        )

"""Compile competing citation routes and question-specific Lean witnesses."""

import csv
import json
import sys
from pathlib import Path

from evaluation.lean_science import decode
from evaluation.reliance import certificate, compare, partition, routes


def read(name):
    with Path(__file__).with_name(name + ".csv").open() as f:
        return list(csv.DictReader(f))


def build(out):
    out.mkdir(exist_ok=True, parents=True)
    discovery = read("edition_routes")
    for row in discovery:
        if row["doi_pmid"] != "29025194" or row["xml_pmid"] not in (
            "29025194",
            "22972110",
        ):
            raise ValueError("unexpected discovery source")
        row.update(
            family="CD007498",
            status="agree" if row["doi_pmid"] == row["xml_pmid"] else "other edition",
        )
    rows = read("calendar_eligible") + discovery
    for key in ["doi_pmid", "xml_pmid"]:
        data = routes(rows, key)
        (out / (key + ".lsc")).write_bytes(data)
        edges, _ = decode(data)
        print(key, len(edges), sum(map(len, edges.values())), len(data))
    graph = {}
    lean = ["import Reliance", "open Reliance ClaimTransport"]
    for r in read("claims"):
        k = r["id"]
        if k in graph:
            raise ValueError("duplicate question")
        c = graph[k] = compare(r, rows)
        lean.append(certificate(k, c))
        print(
            k,
            len(c["anchors"]),
            c["envelope"],
            c["point_above"],
            c["interval_above"],
            c["interval_below"],
        )
    keys = ["direction", "interval", "point", "bounds"]
    for i, key in enumerate(keys, 1):
        for c in graph.values():
            c.setdefault("profiles", {})[key] = partition(c, keys[:i])
        print(
            "retaining through",
            key,
            sum(len(c["profiles"][key]) for c in graph.values()),
        )
    (out / "EvidenceGraph.lean").write_text("\n\n".join(lean) + "\n")
    (out / "evidence.json").write_text(json.dumps(graph, indent=2) + "\n")


if __name__ == "__main__":
    build(Path(sys.argv[1]))

"""Trace Duped findings into PubMed reference lists and full-text locations.

A table location is a reading lead. The affected panel and the outcome still
need to be compared in the original articles.
"""

import gzip
import json
import re
import sys
from collections import Counter, defaultdict
from hashlib import sha256
from pathlib import Path

from .citation_fetch import one, validate
from .citation_paths import identify, labels, paths
from .cited_trials import collect, fetch, pmid, record


def catalogue(content):
    data = (
        content.decode("utf-8-sig").strip().removeprefix("const R=").removesuffix(";")
    )
    ids, papers, findings = {}, {}, set()
    for row in json.loads(data):
        if row["s"] != "dupes":
            continue
        key = row["id"]
        if not key or key in findings or not row["p"]:
            raise ValueError("bad finding")
        findings.add(key)
        for p in row["p"]:
            pmc, m = p["id"], p["m"]
            if not re.fullmatch(r"PMC[1-9][0-9]*", pmc) or (
                m and not re.fullmatch(r"[1-9][0-9]*", m)
            ):
                raise ValueError("invalid article identifier")
            if ids.setdefault(pmc, m) != m:
                raise ValueError("inconsistent article identifiers")
            if not m:
                continue
            entry = papers.setdefault(
                int(m), {"pmc": pmc, "doi": p["d"], "findings": []}
            )
            if (entry["pmc"], entry["doi"]) != (pmc, p["d"]):
                raise ValueError("conflicting article")
            entry["findings"].append(key)
    if not papers:
        raise ValueError("no indexed papers")
    return papers, sorted(k for k, v in ids.items() if not v)


def reverse(papers, edges):
    if set(edges) != set(papers):
        raise ValueError("incomplete seed coverage")
    inv = defaultdict(set)
    for seed, targets in edges.items():
        if len(set(targets)) != len(targets):
            raise ValueError("duplicate link")
        for target in targets:
            if type(target) is not int or target <= 0 or seed == target:
                raise ValueError("invalid citing PMID")
            inv[target].add(seed)
    return inv


def analyse(content, edges, records):
    papers, omitted = catalogue(content)
    inv = reverse(papers, edges)
    multi = {k: v for k, v in inv.items() if len(v) > 1}
    candidates = {}
    for k, seeds in multi.items():
        if k not in records:
            continue
        r = records[k]
        if r["index_match"] or r["title_match"]:
            candidates[k] = {
                field: r[field]
                for field in (
                    "pmc",
                    "doi",
                    "types",
                    "title",
                    "index_match",
                    "title_match",
                    "retracted",
                )
            }
            candidates[k].update(
                seeds=sorted(seeds), confirmed=sorted(seeds.intersection(r["refs"]))
            )
    return {
        "snapshot": sha256(content).hexdigest(),
        "seeds": len(papers),
        "unindexed": omitted,
        "citations": sum(map(len, inv.values())),
        "citing": len(inv),
        "multiple": len(multi),
        "missing": len(multi.keys() - records.keys()),
        "candidates": candidates,
    }


def locate(folder, papers, report):
    for k, r in report["candidates"].items():
        acq = one(folder, k, r)
        r["acquisition"] = acq
        if acq["status"] != "matched":
            continue
        raw = gzip.decompress((folder / f"{k}.xml.gz").read_bytes())
        article = validate(raw, k, r)
        refs = labels(article)
        locations = paths(article, refs)
        r["mentions"] = {}
        for s in r["seeds"]:
            state, rid = identify(refs, s, papers[s]["doi"])
            r["mentions"][s] = {
                "state": state,
                "anchor": rid,
                "findings": papers[s]["findings"],
                "locations": locations.get(rid, []),
            }
    report["retrieval"] = dict(
        Counter(r["acquisition"]["status"] for r in report["candidates"].values())
    )


def main(snapshot, folder):
    content = snapshot.read_bytes()
    papers, _ = catalogue(content)
    folder.mkdir(parents=True, exist_ok=True)
    manifest = {"batches": {}}
    edges = collect(folder, set(papers), manifest)
    ids = {k for k, v in reverse(papers, edges).items() if len(v) > 1}
    records = {pmid(x): record(x) for x in fetch(folder, ids, "multi", manifest)}
    report = analyse(content, edges, records)
    links = json.dumps(edges, sort_keys=True, separators=(",", ":")).encode()
    report["links_sha256"] = sha256(links).hexdigest()
    (folder / "graph.json").write_bytes(links)
    jats = folder / "jats"
    jats.mkdir(exist_ok=True)
    locate(jats, papers, report)
    (folder / "forward.json").write_text(json.dumps(report, sort_keys=True, indent=2))
    print({**report, "candidates": len(report["candidates"])})


if __name__ == "__main__":
    main(*map(Path, sys.argv[1:]))

"""Read the ten Europe PMC forward searches. Never treat a missing full text as a negative."""

import gzip
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

from evaluation.citation_fetch import validate
from evaluation.citation_paths import labels, text
from evaluation.citation_scope import screen

# Explicit centre counts in article methods/abstracts. Two source settings unresolved.
SITES = {
    43: "single",
    44: "single",
    45: "unknown",
    46: "unknown",
    47: "multiple",
    48: "single",
    49: "multiple",
    50: "single",
    51: "multiple",
    52: "multiple",
}


def read(folder, record):
    raw = gzip.decompress((folder / "xml" / (record["id"] + ".xml.gz")).read_bytes())
    return validate(raw, record["id"], {"pmc": record["pmcid"], "doi": record.get("doi")})


def graph(folder):
    root = read(
        folder, {"id": "40573442", "pmcid": "PMC12197689", "doi": "10.3390/v17060851"}
    )
    edges = defaultdict(dict)
    records = {}
    more = json.loads((folder / "icu-more.json").read_text())
    for k, scope in SITES.items():
        ref = labels(root)[f"B{k}-viruses-17-00851"]
        ids = {v.get("pub-id-type"): text(v) for v in ref.findall(".//pub-id")}
        batch = json.loads((folder / f"icu-ref{k}.json").read_text())
        if len(batch) >= 1000:
            raise ValueError("paginate citation search")
        for record in batch:
            q = record["source"] + ":" + record["id"]
            edges[q][ids["pmid"]] = (scope, ids["doi"])
            records[q] = (
                more.get(record["id"], record) if record["source"] == "MED" else record
            )
    for q, r in records.items():
        base = {"citing": q, "links": len(edges[q])}
        if r["source"] != "MED" or not r.get("pmcid"):
            yield dict(base, state="no MED/PMC join")
            continue
        try:
            a = read(folder, r)
        except FileNotFoundError:
            yield dict(base, state="unavailable")
            continue
        yield dict(base, state="matched", checks=list(screen(a, edges[q])))


def main(folder):
    articles = list(graph(folder))
    checks = [c for a in articles for c in a.get("checks", [])]
    print(
        "articles",
        len(articles),
        Counter(a["state"] for a in articles),
        "edges",
        sum(a["links"] for a in articles),
    )
    print(
        "matched edges",
        len(checks),
        Counter(c["status"] for c in checks),
        "with context",
        sum(bool(c["contexts"]) for c in checks),
        "contexts",
        sum(c["contexts"] for c in checks),
    )
    print(
        "tags",
        sum((Counter(c["tags"]) for c in checks), Counter()),
        "nominated",
        sum(bool(c["inspect"]) for c in checks),
    )
    for a in articles:
        for c in a.get("checks", []):
            if c["pmid"] == "36454978" or c["inspect"]:
                print(
                    a["citing"],
                    c["pmid"],
                    c["contexts"],
                    c["ranges"],
                    c["tags"],
                    len(c["inspect"]),
                )


if __name__ == "__main__":
    main(Path(sys.argv[1]))

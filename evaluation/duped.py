"""Join a Duped CSV or static data snapshot to our index. Never execute JS."""

import csv
import io
import json
import re
import sys
from collections import defaultdict
from hashlib import sha256
from pathlib import Path

from findings.build import normalize


def records(content):
    data = content.decode("utf-8-sig").strip()
    if data.startswith("const R="):
        for row in json.loads(data.removeprefix("const R=").removesuffix(";")):
            yield row["id"], row["s"], [(p["id"], p["d"]) for p in row["p"]]
        return
    reader = csv.DictReader(io.StringIO(data, newline=""))
    fields = reader.fieldnames or []
    columns = [
        k.removesuffix("_pmcid") for k in fields if re.fullmatch(r"paper\d+_pmcid", k)
    ]
    if not columns or not {
        "finding",
        "section",
        *(k + "_doi" for k in columns),
    }.issubset(fields):
        raise ValueError("unknown Duped export")
    for row in reader:
        yield (
            row["finding"],
            row["section"],
            [
                (row[k + "_pmcid"], row[k + "_doi"])
                for k in columns
                if row[k + "_pmcid"]
            ],
        )


def compare(content, index):
    ours = defaultdict(set)
    for r in index:
        for doi in r["dois"]:
            if key := normalize(doi):
                ours[key].add((r["id"], r["status"]))
    groups = defaultdict(dict)
    for key, section, papers in records(content):
        if not key or not section or key in groups[section] or not papers:
            raise ValueError("missing or repeated finding")
        if any(not re.fullmatch(r"PMC[1-9]\d*", pmc) for pmc, _ in papers):
            raise ValueError("invalid PMCID")
        groups[section][key] = {(pmc, normalize(d)) for pmc, d in papers}
    summary = {}
    for section, items in groups.items():
        pmcs = {p for row in items.values() for p, _ in row}
        dois = {d for row in items.values() for _, d in row if d}
        hits = [
            {"doi": d, "record": i, "status": s, "finding": k}
            for k, row in items.items()
            for d in sorted({d for _, d in row if d in ours})
            for i, s in sorted(ours[d])
        ]
        summary[section] = {
            "findings": len(items),
            "articles": len(pmcs),
            "dois": len(dois),
            "across_articles": sum(
                len({p for p, _ in row}) > 1 for row in items.values()
            ),
            "candidate_matches": hits,
        }
    return {
        "sha256": sha256(content).hexdigest(),
        "index_dois": len(ours),
        "sections": summary,
    }


if __name__ == "__main__":
    index = Path(__file__).resolve().parents[1] / "findings" / "index.json"
    print(
        json.dumps(
            compare(Path(sys.argv[1]).read_bytes(), json.loads(index.read_text())),
            indent=2,
        )
    )

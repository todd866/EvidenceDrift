"""Read the DOI and PubMed caches offline unless --fetch-med is specified."""

import gzip
import json
import sys
from hashlib import sha256
from pathlib import Path

from defusedxml import ElementTree as ET
from evaluation.notice_collect import load
from evaluation.notice_frame import frame
from evaluation.notice_types import evaluate
from evaluation.pubmed_pairs import article


def health(root, rows, download):
    folder = root / "medical-notices"
    ids = {
        int(mid)
        for r in rows
        if r["health"]
        for k in ("notice_pmids", "target_pmids")
        for mid in r[k]
    }
    if download:
        from evaluation.pubmed_collect import fetch

        folder.mkdir(exist_ok=True)
        for _ in fetch(folder, ids, "health", {"batches": {}, "queries": []}):
            pass
    files = json.loads((folder / "index.json").read_text())["batches"]["health"]
    requested = set()
    med = {}
    for batch in files:
        data = (folder / batch["file"]).read_bytes()
        if sha256(data).hexdigest() != batch["sha256"]:
            raise ValueError("MED digest mismatch")
        here = set(batch["requested"])
        if requested & here:
            raise ValueError("overlapping batches")
        requested.update(here)
        got = set()
        for item in ET.fromstring(gzip.decompress(data)):
            row = article(item)
            if row.pmid in med or row.pmid not in here:
                raise ValueError("unexpected PMID")
            med[row.pmid] = row
            got.add(row.pmid)
        if sorted(here - got) != batch["missing"]:
            raise ValueError("unexpected missing IDs")
    if requested != ids:
        raise ValueError("incomplete MED frame")
    return med, {f["file"]: f["sha256"] for f in files}


def report(root, download=False):
    counts, rows = frame(root.parent / "2026-12-24.csv")
    works, pages = load(root, rows)
    med, files = health(root, rows, download)
    result, labels = evaluate(rows, works, med)
    out = {
        "frame": counts,
        "works": len(works),
        "pages": len(pages),
        "med": len(med),
        "result": result,
    }
    (root / "notice-results.json").write_text(json.dumps(out, indent=2) + "\n")
    (root / "notice-files.json").write_text(
        json.dumps({"crossref": pages, "med": files}, indent=2)
    )
    with (root / "notice-evidence.jsonl").open("w") as fh:
        for r in rows:
            key = (r["kind"], r["notice"], r["target"])
            fh.write(json.dumps({**r, **labels[key]}) + "\n")
    print(counts, len(works), len(med), flush=True)


if __name__ == "__main__":
    report(Path(sys.argv[1]), "--fetch-med" in sys.argv[2:])

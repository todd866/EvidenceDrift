"""Follow trials into indexed reviews. Keep the trial, report and review distinct."""

import gzip
import json
import sys
from hashlib import sha256
from pathlib import Path

from .review_frame import fetch_page

FILTER = 'SRC:MED AND (PUB_TYPE:"Meta-Analysis" OR PUB_TYPE:"Systematic Review" OR PUB_TYPE:"Practice Guideline" OR PUB_TYPE:"Guideline")'


def records(folder, query, online):
    cursor = "*"
    total = None
    seen = set()
    while True:
        path = folder / (sha256((query + "\n" + cursor).encode()).hexdigest() + ".gz")
        if not path.exists():
            if not online:
                raise FileNotFoundError(path)
            page = fetch_page(cursor, query, "lite", 250)
            tmp = path.with_suffix(".tmp")
            tmp.write_bytes(gzip.compress(json.dumps(page).encode(), mtime=0))
            tmp.replace(path)
        page = json.loads(gzip.decompress(path.read_bytes()))
        if total is None:
            total = page["total"]
        if (page["query"], page["cursor"], page["total"]) != (query, cursor, total):
            raise ValueError("changed query")
        for r in page["hits"]:
            p = r["id"]
            if r["source"] != "MED" or not p.isdigit() or p in seen:
                raise ValueError("bad record")
            seen.add(p)
            yield r
        if len(seen) == total:
            return
        if (
            len(seen) > total
            or not page["hits"]
            or not page["next"]
            or page["next"] == cursor
        ):
            raise ValueError("incomplete")
        cursor = page["next"]


def trace(cases, folder, online=False):
    folder.mkdir(exist_ok=True, parents=True)
    pmids = sorted({p for r in cases.values() for p in r["papers"]})
    if not all(p.isdigit() for p in pmids):
        raise ValueError("invalid PMID")
    sources = {
        r["id"]: r
        for r in records(
            folder,
            "SRC:MED AND (" + " OR ".join("EXT_ID:" + p for p in pmids) + ")",
            online,
        )
    }
    if sorted(sources) != pmids:
        raise ValueError("missing reports")
    edges = {}
    for k, r in cases.items():
        q = (
            "("
            + " OR ".join("CITES:" + p + "_MED" for p in sorted(r["papers"]))
            + ") AND "
            + FILTER
        )
        edges[k] = list(records(folder, q, online))
        print(k, len(edges[k]), sum(bool(x.get("pmcid")) for x in edges[k]), flush=True)
    return {"sources": sources, "edges": edges}


if __name__ == "__main__":
    cases = json.loads(Path(sys.argv[1]).read_text())
    folder = Path(sys.argv[2])
    result = trace(cases, folder, "--online" in sys.argv)
    (folder / "index.json").write_text(json.dumps(result, sort_keys=True))

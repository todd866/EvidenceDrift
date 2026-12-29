"""Validate open review copies and count trial-specific evidence paths."""

import gzip
import json
import sys
from collections import Counter
from pathlib import Path

from .citation_fetch import one, validate
from .citation_paths import identify, labels, paths
from .within_score import combine


def locate(root, source_ids, sources):
    refs = labels(root)
    anchors = paths(root, refs)
    matched = {}
    for p in source_ids:
        doi = sources[p].get("doi")
        if not doi:
            raise ValueError("missing source DOI")
        state, rid = identify(refs, p, doi)
        if state == "identified":
            matched[p] = [a["block"] for a in anchors.get(rid, [])]
    return matched


def stats(cases, votes, index, folder, online=False):
    if set(index["edges"]) != set(cases):
        raise ValueError("wrong frame")
    count = Counter()
    used = set()
    for k, r in cases.items():
        if combine(r, votes, None) in ("YY", "NN"):
            continue
        count["trials"] += 1
        for article in index["edges"][k]:
            p = article["id"]
            if (k, p) in used:
                raise ValueError("duplicate trial-review pair")
            used.add((k, p))
            count["pairs"] += 1
            record = {
                "pmc": article.get("pmcid"), "doi": article.get("doi"), "types": [], "seeds": []
            }
            path = folder / (p + ".xml.gz")
            if not record["pmc"]:
                count["no_pmc"] += 1
                continue
            if not online and (
                not path.exists() or not (folder / (p + ".json")).exists()
            ):
                count["unavailable"] += 1
                continue
            if one(folder, p, record)["status"] != "matched":
                count["unavailable"] += 1
                continue
            root = validate(gzip.decompress(path.read_bytes()), p, record)
            count["available"] += 1
            found = locate(root, r["papers"], index["sources"])
            count["identified"] += bool(found)
            count["several"] += len(found) > 1
            count["located"] += any(found.values())
            count["table"] += any("tr" in v for v in found.values())
    return count


if __name__ == "__main__":
    cases = json.loads(Path(sys.argv[1]).read_text())
    votes = dict(z.split("|") for z in Path(sys.argv[2]).read_text().splitlines())
    t = Path(sys.argv[3])
    folder = t / "xml"
    folder.mkdir(exist_ok=True)
    print(
        stats(
            cases,
            votes,
            json.loads((t / "index.json").read_text()),
            folder,
            "--online" in sys.argv,
        )
    )

"""Replay a fixed forward citation cohort without assuming a retraction."""

import json
import re
import sys
from pathlib import Path
from urllib.parse import urlencode

from .citation_fetch import main, retrieve
from .citation_paths import run


def lookup(ids, seed, download=retrieve):
    if (
        not ids
        or len(ids) != len(set(ids))
        or not all(re.fullmatch("[1-9][0-9]*", k) for k in [seed, *ids])
        or seed in ids
    ):
        raise ValueError("invalid PMID frame")
    rows = {}
    for start in range(0, len(ids), 60):
        batch = ids[start : start + 60]
        query = "SRC:MED AND (" + " OR ".join("EXT_ID:" + k for k in batch) + ")"
        url = "https://www.ebi.ac.uk/europepmc/webservices/rest/search?" + urlencode(
            {"query": query, "format": "json", "pageSize": 100}
        )
        result = json.loads(download(url))
        items = result["resultList"]["result"]
        if (
            result["hitCount"] != len(batch)
            or len(items) != len(batch)
            or {x["id"] for x in items} != set(batch)
            or any(x["source"] != "MED" for x in items)
        ):
            raise ValueError("missing, duplicated or unrelated metadata")
        for x in items:
            rows[x["id"]] = {
                "pmc": x.get("pmcid"),
                "doi": x.get("doi"),
                "types": x.get("pubType", "").split("; "),
                "seeds": [int(seed)],
                "year": x.get("pubYear"),
            }
    return {"reviews": rows}


def replay(frame, folder):
    seed = frame["pmid"]
    doi = frame["doi"]
    if not re.fullmatch(r"10\.\d{4,9}/\S+", doi):
        raise ValueError("invalid DOI")
    screen = json.dumps(lookup(frame["citing_pmids"], seed), sort_keys=True)
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / "screen.json"
    if path.exists() and path.read_text() != screen:
        raise ValueError("metadata changed, use a separate folder for this edition")
    path.write_text(screen)
    main(folder)
    data = run(folder, {int(seed): doi})
    data["index"] = {"pmid": seed, "doi": doi}
    (folder / "paths.json").write_text(json.dumps(data, sort_keys=True))
    return data["counts"]


if __name__ == "__main__":
    print(replay(json.loads(Path(sys.argv[1]).read_text()), Path(sys.argv[2])))

"""Count Crossref retraction targets in both directions, once per DOI.

A notice's update-to names the affected article. An article's updated-by
names the notice. A publisher may use the article's DOI for both. A
title marker is a separate observation. Neither dates nor cause are
inferred here. Supply the full records including both relation fields.
"""

import json
import re
from pathlib import Path


def doi(raw):
    if raw is None:
        raise ValueError("missing DOI")
    if not isinstance(raw, str):
        raise TypeError("expected a DOI string")
    key = re.sub(r"^(?:doi:\s*|https?://(?:dx\.)?doi\.org/)", "", raw.strip().lower())
    if not re.fullmatch(r"10\.\d{4,9}/\S+", key):
        raise ValueError("invalid DOI")
    return key


def inventory(records):
    """Return DOI lists, including incomplete and self-referential links."""
    outgoing, incoming, loop = set(), set(), set()
    titles, marked = set(), set()
    for row in records:
        key = doi(row.get("DOI"))
        names = row.get("title", [])
        if not isinstance(names, list) or not all(isinstance(x, str) for x in names):
            raise ValueError("expected a list of titles")
        if any(x.strip() for x in names):
            titles.add(key)
        if any(re.match(r"^\s*retracted\s*:", x, re.IGNORECASE) for x in names):
            marked.add(key)
        for field in ("update-to", "updated-by"):
            links = row.get(field, [])
            if not isinstance(links, list):
                raise TypeError("expected a list of update links")
            for rel in links:
                if not isinstance(rel, dict) or not rel.get("type"):
                    raise ValueError("missing update type")
                if rel["type"] != "retraction":
                    continue
                other = doi(rel.get("DOI"))
                if field == "update-to":
                    outgoing.add(other)
                else:
                    incoming.add(key)
                if key == other:
                    loop.add(key)
    targets = outgoing | incoming
    return {
        "targets": sorted(targets),
        "both": sorted(outgoing & incoming),
        "outgoing_only": sorted(outgoing - incoming),
        "incoming_only": sorted(incoming - outgoing),
        "self_linked": sorted(loop),
        "without_retracted_title": sorted((targets & titles) - marked),
        "title_only": sorted(marked - targets),
        "without_title_record": sorted(targets - titles),
    }


def works(paths):
    """Read work or work-list responses. Permit pages and repeat observations."""
    for path in paths:
        data = json.loads(path.read_bytes())
        if data.get("status") != "ok":
            raise ValueError("Crossref response is not successful")
        body = data["message"]
        if "items" in body:
            yield from body["items"]
        else:
            yield body


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("responses", nargs="+", type=Path)
    result = inventory(works(parser.parse_args().responses))
    print(json.dumps(result, indent=2))

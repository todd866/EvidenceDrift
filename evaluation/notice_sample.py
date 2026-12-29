"""Deterministic document-role audit of a sample from the double-list overlap."""

import hashlib
import json
import re
import sys
import time
from collections import Counter, defaultdict
from pathlib import Path
from urllib import parse, request

from evaluation.notice_links import doi
from evaluation.review_frame import fetch_page


def select(data, n=100):
    def order(d):
        return hashlib.sha256(("LeanScience-roles-v1:" + d).encode()).hexdigest()

    return sorted(
        (
            k
            for k, x in data.items()
            if x["annulled"] and x["hits"] and not x["incomplete"] and not x["other"]
        ),
        key=order,
    )[:n]


def sample(data, out, online=False):
    dois = select(data)
    out.mkdir(exist_ok=True, parents=True)
    indexed = defaultdict(list)
    for i in range(0, len(dois), 15):
        keys = dois[i : i + 15]
        q = "SRC:MED AND (" + " OR ".join('DOI:"' + d + '"' for d in keys) + ")"
        path = out / f"page{i}.json"
        if online and not path.exists():
            path.write_text(json.dumps(fetch_page("*", q)))
        page = json.loads(path.read_text())
        if page["query"] != q or page["total"] != len(page["hits"]):
            raise ValueError("different query")
        for item in page["hits"]:
            k = doi(item["doi"])
            if k not in keys or item["source"] != "MED":
                raise ValueError("different record")
            indexed[k].append(item)
    counts = Counter(selected=len(dois))
    for i, k in enumerate(dois):
        if len(indexed[k]) == 1:
            counts["MED"] += 1
            tags = indexed[k][0]["pubTypeList"]["pubType"]
            counts["MED notice"] += bool(
                set(tags) & {"Retraction Notice", "Retraction of Publication"}
            )
        elif indexed[k]:
            counts["ambiguous MED"] += 1
        f = out / f"cross-{i}.json"
        if online and not f.exists():
            time.sleep(0.5)
            try:
                with request.urlopen(
                    "https://api.crossref.org/works/" + parse.quote(k, safe="/"),
                    timeout=18,
                ) as response:
                    f.write_bytes(response.read())
            except OSError:
                continue
        if not f.exists():
            continue
        m = json.loads(f.read_text())["message"]
        if doi(m["DOI"]) != k:
            raise ValueError("different DOI")
        counts["Crossref"] += 1
        hits = set(data[k]["hits"])
        exact = [r for r in m.get("update-to", []) if doi(r["DOI"]) in hits]
        publisher = {doi(r["DOI"]) for r in exact if r.get("source") == "publisher"}
        retract = {
            doi(r["DOI"])
            for r in exact
            if r.get("source") == "publisher" and r.get("type") == "retraction"
        }
        title = any(
            re.search(r"\b(retraction|withdrawal)\b", x, re.IGNORECASE)
            for x in m.get("title", [])
        )
        counts["publisher matches all targets"] += hits == publisher
        counts["publisher retraction for all"] += hits == retract
        counts["notice word in title"] += title
    return dict(counts)


if __name__ == "__main__":
    print(
        sample(
            json.loads(Path(sys.argv[1]).read_text()),
            Path(sys.argv[2]),
            "--fetch" in sys.argv[3:],
        )
    )

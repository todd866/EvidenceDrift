"""Follow a frozen set of PubMed retraction pairs to the records citing them.

A citation is a lead. To count a trial in a pooled comparison we still need
the actual review and the corresponding study row.
"""

import json
import re
import sys
from collections import defaultdict
from hashlib import sha256
from pathlib import Path

from .pubmed_collect import cached, fetch, pmid

LINK = "pubmed_pubmed_citedin"
TYPES = {"Meta-Analysis", "Systematic Review", "Guideline", "Practice Guideline"}
TITLE = re.compile(
    r"\b(?:meta[\s-]?analys[ei]s|systematic review|guidelines?)\b", re.IGNORECASE
)


def cohort(rows):
    seeds = {}
    for row in rows:
        if row["kind"] != "Retraction" or not row["med_pair"]:
            continue
        (a,) = map(int, row["target_pmids"])
        (n,) = map(int, row["notice_pmids"])
        if a in seeds or n == a or min(a, n) < 1 or not row["health"]:
            raise ValueError("inconsistent retraction pair")
        seeds[a] = n
    if not seeds:
        raise ValueError("no eligible pairs")
    return seeds


def unpack(raw, expected):
    response = json.loads(raw)
    if response.get("error") or response.get("errors"):
        raise ValueError("ELink response contains errors")
    edges = {}
    for x in response["linksets"]:
        if x.get("error") or x.get("errors") or x["dbfrom"] != "pubmed":
            raise ValueError("invalid ELink result")
        # With repeated id parameters, each LinkSet represents one source.
        (original,) = map(int, x["ids"])
        blocks = x.get("linksetdbs", [])
        if original in edges or len(blocks) > 1:
            raise ValueError("ambiguous ELink result")
        cited = []
        if blocks:
            block = blocks[0]
            if block["linkname"] != LINK or block["dbto"] != "pubmed":
                raise ValueError("wrong ELink direction")
            cited = list(map(int, block["links"]))
        if len(cited) != len(set(cited)) or any(x <= 0 for x in cited):
            raise ValueError("bad or duplicate PMID")
        edges[original] = sorted(cited)
    if set(edges) != set(expected):
        raise ValueError("incomplete ELink coverage")
    return edges


def collect(root, seeds, manifest):
    links = {}
    ids = sorted(seeds)
    manifest["links"] = []
    for offset in range(0, len(ids), 48):
        batch = ids[offset : offset + 48]
        name = sha256(",".join(map(str, batch)).encode()).hexdigest()
        raw, meta = cached(
            root / ("cited-" + name + ".json.gz"),
            "elink",
            {"dbfrom": "pubmed", "id": batch, "retmode": "json", "linkname": LINK},
            lambda buf, batch=batch: unpack(buf, batch),
        )
        links.update(unpack(raw, batch))
        manifest["links"].append(dict(**meta, requested=batch))
    return links


def record(xml):
    types = {
        t.text
        for t in xml.findall(
            "MedlineCitation/Article/PublicationTypeList/PublicationType"
        )
    }
    ids = defaultdict(set)
    for x in xml.findall("PubmedData/ArticleIdList/ArticleId"):
        if x.text:
            ids[x.get("IdType")].add(x.text.strip())
    title = xml.find("MedlineCitation/Article/ArticleTitle")
    title = " ".join("".join(title.itertext()).split()) if title is not None else ""
    refs = {
        int(r.text)
        for r in xml.findall(".//Reference/ArticleIdList/ArticleId[@IdType='pubmed']")
        if r.text and r.text.isdigit()
    }

    def single(name):
        return next(iter(ids[name])) if len(ids[name]) == 1 else None

    return {
        "title": title,
        "doi": single("doi"),
        "pmc": single("pmc"),
        "types": sorted(types),
        "index_match": bool(types & TYPES),
        "title_match": bool(TITLE.search(title)),
        "retracted": "Retracted Publication" in types,
        "refs": refs,
    }


def report(seeds, links, records):
    if set(seeds) != set(links):
        raise ValueError("PMID coverage changed")
    reverse = defaultdict(set)
    notice_edges = 0
    for a, works in links.items():
        for c in works:
            if c == seeds[a]:
                notice_edges += 1
            else:
                reverse[c].add(a)
    counts = {
        "originals": len(seeds),
        "zero_links": sum(not x for x in links.values()),
        "links": sum(map(len, links.values())),
        "own_notice": notice_edges,
        "citing": len(reverse),
        "unavailable": 0,
        "other_notices": 0,
        "typed": 0,
        "title_only": 0,
    }
    reviews = {}
    for c, articles in sorted(reverse.items()):
        if c not in records:
            counts["unavailable"] += 1
            continue
        r = records[c]
        if set(r["types"]) & {
            "Retraction Notice",
            "Retraction of Publication",
            "Published Erratum",
            "Expression of Concern",
        }:
            counts["other_notices"] += 1
            continue
        if not (r["index_match"] or r["title_match"]):
            continue
        counts["typed" if r["index_match"] else "title_only"] += 1
        reviews[c] = {k: v for k, v in r.items() if k != "refs"}
        reviews[c].update(
            seeds=sorted(articles), confirmed_reference_ids=sorted(articles & r["refs"])
        )
    counts.update(
        reviews=len(reviews),
        review_links=sum(len(x["seeds"]) for x in reviews.values()),
        review_sources=len({a for r in reviews.values() for a in r["seeds"]}),
        with_multiple=sum(len(x["seeds"]) > 1 for x in reviews.values()),
    )
    return {"counts": counts, "reviews": reviews}


def main(folder):
    raw = (folder / "notice-evidence.jsonl").read_bytes()
    seeds = cohort(map(json.loads, raw.splitlines()))
    root = folder / "cited-trials"
    root.mkdir(exist_ok=True)
    manifest = {"frame": sha256(raw).hexdigest(), "batches": {}}
    links = collect(root, seeds, manifest)
    targets = {c for a, v in links.items() for c in v if c != seeds[a]}
    (root / "links.json").write_text(json.dumps(links, sort_keys=True))
    print("links", len(seeds), sum(map(len, links.values())), len(targets), flush=True)
    records = {pmid(x): record(x) for x in fetch(root, targets, "citing", manifest)}
    result = report(seeds, links, records)
    (root / "screen.json").write_text(json.dumps(result, sort_keys=True))
    print(result["counts"], flush=True)


if __name__ == "__main__":
    main(Path(sys.argv[1]))

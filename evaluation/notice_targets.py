"""Compare the 2025 abstract cohort against dated signals. Preserve document roles."""

import csv
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

from defusedxml import ElementTree as ET
from evaluation.notice_citations import check, csv_rows, key
from evaluation.notice_types import links
from evaluation.pubmed_pairs import article
from evaluation.review_frame import reconcile
from evaluation.signal_map import matrix, tabulate

QUERY = "SRC:MED AND TITLE:withdrawn AND (TITLE:letter OR TITLE:comment OR TITLE:response OR TITLE:reply)"


def join(items, registry, screener):
    groups = matrix(items, {}, registry)
    index = defaultdict(set)
    for r in items:
        d = key(r.get("doi"))
        if d:
            index[d].add(r["id"])
        if "Retracted Publication" in r.get("pubTypeList", {}).get("pubType", []):
            groups["MED"].add(r["id"])
    observed = set()
    for row in screener:
        src = "pps " + row["source"]
        observed.add(src)
        ids = index.get(key(row["doi"]), set())
        if len(ids) > 1:
            raise ValueError("ambiguous DOI")
        groups[src].update(ids)
    if len(observed) != 10:
        raise ValueError("expected ten detector streams")
    groups["DOI"] = {k for ids in index.values() for k in ids}
    rw = groups["Retraction"]
    ann = groups["pps annulled"]
    med = groups["MED"]
    groups["all three"] = rw & ann & med
    groups["MED only vs RW and annulled"] = med - (rw | ann)
    return groups


def read(path):
    root = ET.parse(path)
    out = {}
    for r in root.findall("./PubmedArticle"):
        a = article(r)
        if a.pmid in out:
            raise ValueError("duplicate PMID")
        title = r.find("./MedlineCitation/Article/ArticleTitle")
        out[a.pmid] = (a, "".join(title.itertext()) if title is not None else "")
    return out


def paired(originals, notices):
    pairs = []
    for nid, (n, title) in notices.items():
        for typ, k in n.links:
            if typ != "RetractionOf":
                continue
            a, name = originals[k]
            if ("RetractionIn", nid) not in a.links:
                raise ValueError("missing return edge")
            if "Retracted Publication" not in a.types:
                raise ValueError("missing status")
            pairs.append((a, n, quotes(title, name)))
    return pairs


def quotes(title, name):
    def norm(s):
        return re.sub("[^a-z0-9]", "", s.lower())

    return bool(
        name
        and norm(name)
        and norm(title) == "withdrawnlettertotheeditoron" + norm(name)
    )


def cross(folder, a, n):
    def load(obj):
        msg = json.loads((folder / f"{obj.pmid}.json").read_text())["message"]
        if not obj.doi or key(msg["DOI"]) != obj.doi:
            raise ValueError("edition identity mismatch")
        return msg

    orig = load(a)
    notice = load(n)
    if a.doi == n.doi:
        raise ValueError("shared DOI")
    forward = links(notice, "update-to", a.doi)
    back = links(orig, "updated-by", n.doi)
    return (
        sorted({x for v in forward.values() for x in v}),
        sorted({x for v in back.values() for x in v}),
        sorted(links(notice, "update-to", n.doi).get("retraction-watch", set())),
    )


def replay(root, archive):
    z = root / "berlin"
    with (
        check(z / "data.zip") as source,
        archive.open(encoding="utf-8-sig", newline="") as f,
    ):
        g = join(reconcile(root), csv.DictReader(f), csv_rows(source, "pps"))
    p = z / "pm"
    med = read(p / "0.xml")
    notices = read(p / "notices.xml")
    edges = paired(med, notices)
    if {str(a.pmid) for a, _, _ in edges} != g["MED"] or {
        n.pmid for _, n, _ in edges
    } != set(notices):
        raise ValueError("incomplete notice coverage")
    counts = Counter()
    for a, n, _ in edges:
        f, b, _ = cross(p, a, n)
        counts[(tuple(f), tuple(b))] += 1
    l = z / "letters"
    page = json.loads((l / "query.json").read_text())
    docs = read(l / "letters.xml")
    if (
        page["query"] != QUERY
        or len(docs) != page["total"]
        or set(docs) != {int(r["id"]) for r in page["hits"] if r["source"] == "MED"}
    ):
        raise ValueError("incomplete title frame")
    extra = paired(read(l / "targets.xml"), docs)
    cases = {}
    for a, n, q in extra:
        if q:
            cases[a.pmid] = [n.pmid, cross(p if a.pmid in med else l, a, n)]
    return {
        "groups": tabulate(g),
        "crossref": {str(k): v for k, v in counts.items()},
        "title_hits": len(docs),
        "edges": len(extra),
        "cases": cases,
    }


if __name__ == "__main__":
    print(json.dumps(replay(Path(sys.argv[1]), Path(sys.argv[2])), indent=2))

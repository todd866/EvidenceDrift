"""Cache article/notice pairs and Crossref metadata for the role comparison."""

import json
import sys
import time
from pathlib import Path
from urllib.parse import quote, urlencode
from urllib.request import urlopen

from evaluation.notice_targets import QUERY, paired, read
from evaluation.review_frame import fetch_page, reconcile


def cache(path, url):
    if path.exists():
        return
    time.sleep(0.5)
    with urlopen(url, timeout=60) as f:
        data = f.read()
    tmp = path.with_suffix(".part")
    tmp.write_bytes(data)
    tmp.replace(path)


def fetch(ids, path):
    if not 0 < len(ids) <= 150:
        raise ValueError("size outside snapshot range")
    cache(
        path,
        "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?"
        + urlencode(
            {"db": "pubmed", "retmode": "xml", "id": ",".join(map(str, sorted(ids)))}
        ),
    )
    docs = read(path)
    if set(docs) != set(ids):
        raise ValueError("different PubMed identifiers")
    return docs


def partners(docs, relation):
    return {k for a, _ in docs.values() for typ, k in a.links if typ == relation}


def acquire(root):
    p = root / "berlin" / "pm"
    l = root / "berlin" / "letters"
    for folder in (p, l):
        folder.mkdir(exist_ok=True, parents=True)
    ids = {
        int(r["id"])
        for r in reconcile(root)
        if "Retracted Publication" in r.get("pubTypeList", {}).get("pubType", [])
    }
    med = fetch(ids, p / "0.xml")
    notices = fetch(partners(med, "RetractionIn"), p / "notices.xml")
    query = l / "query.json"
    if not query.exists():
        query.write_text(json.dumps(fetch_page("*", QUERY, "idlist", 1000)))
    page = json.loads(query.read_text())
    if page["query"] != QUERY or len(page["hits"]) != page["total"]:
        raise ValueError("title query drift")
    letters = fetch({int(r["id"]) for r in page["hits"]}, l / "letters.xml")
    targets = fetch(partners(letters, "RetractionOf"), l / "targets.xml")
    for folder, pairs in [(p, paired(med, notices)), (l, paired(targets, letters))]:
        for a, n, q in pairs:
            if folder == l and (not q or a.pmid in med):
                continue
            for obj in (a, n):
                if not obj.doi:
                    raise ValueError("missing DOI")
                cache(
                    folder / f"{obj.pmid}.json",
                    "https://api.crossref.org/works/" + quote(obj.doi, safe="/"),
                )


if __name__ == "__main__":
    acquire(Path(sys.argv[1]))

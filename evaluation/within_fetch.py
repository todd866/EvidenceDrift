"""Re-read public results and abstracts for trials with mixed primary p values."""

import gzip
import hashlib
import json
import sys
import time
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import urlopen

from defusedxml import ElementTree as ET

from .channel_fetch import (
    candidates,
    collect,
    fetch_publications,
    parse_pubmed,
    trial_id,
)
from .channel_groups import opposite
from .channel_primary import primary
from .channel_selection import fields


def linked(meta, k):
    tags = set(meta["types"])
    return (
        not meta["protocol"]
        and "Randomized Controlled Trial" in tags
        and not tags.intersection({"Clinical Trial Protocol", "Retracted Publication"})
        and set(meta["nct"] + meta["abstract"]) == {k}
    )


def frame(root):
    items = list(collect(root / "channels"))
    stats = primary(items, root / "channel-primary")
    pubs = fetch_publications(items, root / "channel-pubmed")
    rows = {}
    for x in items:
        k = trial_id(x)
        if not opposite([a for m in stats.get(k, []) for a in m]):
            continue
        ids = sorted(p for p in candidates(x) if p in pubs and linked(pubs[p], k))
        rows[k] = {"industry": fields(x)[0], "pmids": ids, "old": stats[k]}
    return rows


def get(url, folder, online):
    file = folder / (hashlib.sha256(url.encode()).hexdigest() + ".gz")
    if not file.exists():
        if not online:
            raise ValueError("missing batch")
        for j in range(4):
            try:
                time.sleep(1 + 2 * j)
                raw = urlopen(url, timeout=90).read()
                if raw.lstrip().startswith(b"{"):
                    json.loads(raw)
                else:
                    ET.fromstring(raw)
                tmp = file.with_suffix(".part")
                tmp.write_bytes(gzip.compress(raw, mtime=0))
                tmp.replace(file)
                break
            except OSError:
                if j == 3:
                    raise
    return gzip.decompress(file.read_bytes())


def retrieve(root, online=False):
    folder = root / "within"
    folder.mkdir(exist_ok=True)
    rows = frame(root)
    ids = sorted(rows)
    papers = sorted({p for v in rows.values() for p in v["pmids"]})
    print(
        len(ids), sum(bool(v["pmids"]) for v in rows.values()), len(papers), flush=True
    )
    abstracts = {}
    for i in range(0, len(papers), 100):
        part = papers[i : i + 100]
        raw = get(
            "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?"
            + urlencode({"db": "pubmed", "id": ",".join(part), "retmode": "xml"}),
            folder,
            online,
        )
        meta = parse_pubmed(raw)
        if set(meta) != set(part):
            raise ValueError("publication change")
        for a in ET.fromstring(raw).findall("./PubmedArticle"):
            p = a.findtext("./MedlineCitation/PMID")
            abstract = a.findall("./MedlineCitation/Article/Abstract/AbstractText")
            abstracts[p] = [
                " ".join("".join(node.itertext()).split()) for node in abstract
            ]
        for k, r in rows.items():
            if any(not linked(meta[p], k) for p in r["pmids"] if p in meta):
                raise ValueError("link changed")
    for i in range(0, len(ids), 40):
        part = ids[i : i + 40]
        raw = get(
            "https://clinicaltrials.gov/api/v2/studies?"
            + urlencode(
                {
                    "query.id": " OR ".join(part),
                    "fields": "NCTId,OutcomeMeasuresModule",
                    "pageSize": 100,
                }
            ),
            folder,
            online,
        )
        studies = json.loads(raw)["studies"]
        if sorted(map(trial_id, studies)) != part:
            raise ValueError("trial change")
        for x in studies:
            k = trial_id(x)
            m = [
                e
                for e in x["resultsSection"]["outcomeMeasuresModule"]["outcomeMeasures"]
                if e["type"] == "PRIMARY"
            ]
            if [
                [
                    {
                        f: a.get(f)
                        for f in ("pValue", "nonInferiorityType", "statisticalMethod")
                    }
                    for a in e.get("analyses", [])
                ]
                for e in m
            ] != rows[k]["old"]:
                raise ValueError("analysis change " + k)
            rows[k]["measures"] = m
        print(i, len(studies), file=sys.stderr, flush=True)
    return rows, abstracts


if __name__ == "__main__":
    rows, abstracts = retrieve(Path(sys.argv[1]), "--online" in sys.argv)
    print(len(rows), len(abstracts), sum(bool(z) for z in abstracts.values()))

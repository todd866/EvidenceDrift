"""Single-threaded, resumable E-utilities snapshot. Store input outside git."""

import gzip
import json
import sys
import time
from datetime import UTC, datetime
from hashlib import sha256
from pathlib import Path
from urllib import parse, request
from xml.etree import ElementTree as ET


def get(endpoint, params, validate):
    url = (
        "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/"
        + endpoint
        + ".fcgi?"
        + parse.urlencode(dict(db="pubmed", tool="sheettrace", **params), doseq=True)
    )
    for attempt in range(6):
        time.sleep(0.52 * 2**attempt)
        try:
            with request.urlopen(url, timeout=80) as r:
                data = r.read()
            validate(data)
            return data
        except Exception as e:
            print("retry", endpoint, attempt, str(e)[:140], flush=True)
            if attempt == 5:
                raise


def cached(path, endpoint, params, validate):
    if path.exists():
        data = path.read_bytes()
        raw = gzip.decompress(data)
        validate(raw)
    else:
        raw = get(endpoint, params, validate)
        data = gzip.compress(raw, mtime=0)
        part = path.with_suffix(".part")
        part.write_bytes(data)
        part.replace(path)
    return raw, {
        "file": path.name,
        "sha256": sha256(data).hexdigest(),
        "at": datetime.fromtimestamp(path.stat().st_mtime, UTC).isoformat(),
    }


def search(root, query, manifest):
    def valid(buf):
        obj = json.loads(buf)["esearchresult"]
        if (
            obj.get("errorlist")
            or len(set(obj["idlist"])) != int(obj["count"])
            or not obj["idlist"]
        ):
            raise ValueError(
                (obj.get("errorlist"), obj.get("count"), obj.get("warninglist"))
            )

    path = root / ("search-" + sha256(query.encode()).hexdigest()[:18] + ".json.gz")
    data, meta = cached(
        path, "esearch", {"term": query, "retmax": 9999, "retmode": "json"}, valid
    )
    result = json.loads(data)["esearchresult"]
    ids = set(map(int, result["idlist"]))
    print(query, len(ids), flush=True)
    manifest["queries"].append(
        dict(
            **meta,
            query=query,
            count=len(ids),
            translation=result.get("querytranslation"),
        )
    )
    return ids


def pmid(x):
    return int(x.findtext("MedlineCitation/PMID") or x.findtext("BookDocument/PMID"))


def fetch(root, ids, phase, manifest):
    ids = sorted(ids)
    files = []
    manifest["batches"][phase] = files
    for start in range(0, len(ids), 180):
        batch = ids[start : start + 180]
        param = ",".join(map(str, batch))

        def check(buf, batch=batch):
            tree = ET.fromstring(buf)
            found = [pmid(x) for x in tree]
            if (
                tree.tag != "PubmedArticleSet"
                or not found
                or len(set(found)) != len(found)
                or set(found) - set(batch)
            ):
                raise ValueError("unexpected records")

        path = root / ("fetch-" + sha256(param.encode()).hexdigest()[:24] + ".xml.gz")
        buf, meta = cached(path, "efetch", {"id": param, "retmode": "xml"}, check)
        articles = ET.fromstring(buf)
        files.append(
            dict(
                **meta,
                requested=batch,
                missing=sorted(set(batch) - {pmid(x) for x in articles}),
            )
        )
        if start % 1800 == 0 or start + 180 >= len(ids):
            print(phase, min(start + 180, len(ids)), len(ids), flush=True)
        yield from articles
    save(root, manifest)


def refs(x, kinds):
    return {
        int(a.findtext("PMID"))
        for a in x.findall(
            "MedlineCitation/CommentsCorrectionsList/CommentsCorrections"
        )
        if a.get("RefType") in kinds and a.findtext("PMID")
    }


def save(root, m):
    tmp = root / "index.part"
    tmp.write_text(json.dumps(m, sort_keys=True))
    tmp.replace(root / "index.json")


def main(root):
    root.mkdir(exist_ok=True, parents=True)
    m = {"queries": [], "batches": {}}
    concerns = search(root, '"Expression of Concern"[pt]', m)
    retracted = set()
    for year in (2023, 2024, 2025):
        retracted.update(
            search(
                root, f'"Retraction Notice"[pt] AND ({year}[crdt] OR {year}[edat])', m
            )
        )
    save(root, m)
    originals = set()
    for x in fetch(root, concerns, "concerns", m):
        if any(
            t.get("PubStatus") in {"entrez", "pubmed"}
            and t.findtext("Year") in {"2023", "2024"}
            for t in x.findall("PubmedData/History/PubMedPubDate")
        ):
            originals.update(refs(x, {"ExpressionOfConcernFor"}))
    print("originals", len(originals))
    links = set()
    ids = {p + d for p in originals for d in range(-4, 5) if p + d > 0}
    for x in fetch(root, ids, "neighborhood", m):
        links.update(refs(x, {"ExpressionOfConcernIn", "RetractionIn"}))
    for _ in fetch(root, (retracted | links) - concerns, "retractions_and_reverse", m):
        pass
    print("done", len(retracted), len(links - concerns - retracted))


if __name__ == "__main__":
    main(Path(sys.argv[1]))

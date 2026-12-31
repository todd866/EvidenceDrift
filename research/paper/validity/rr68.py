"""Replay the citation search for the source that cautioned against a mortality interpretation."""

import csv
import gzip
import json
import re
import sys
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
from pathlib import Path

from evaluation.citation_fetch import one, validate
from evaluation.citation_paths import labels, paths


def run(t):
    xml = t / "xml"
    xml.mkdir(parents=True, exist_ok=True)

    def meta(r):
        return {"pmc": r.get("pmcid"), "doi": r.get("doi"), "seeds": [], "types": []}

    import urllib.parse
    import urllib.request as u

    b = t / "rr68"
    b.mkdir(exist_ok=True)

    def fetch(file, url):
        f = b / file
        if not f.exists():
            raw = u.urlopen(
                u.Request(url, headers={"User-Agent": "generic-client/1.0"}), timeout=30
            ).read()
            json.loads(raw)
            f.write_bytes(raw)
        return json.loads(f.read_bytes())

    def med(p):
        return fetch(
            p + ".json",
            "https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:"
            + p
            + "%20AND%20SRC:MED&resultType=core&format=json",
        )["resultList"]["result"][0]

    p = "26703860"
    D = fetch(
        p + "-cites.json",
        "https://www.ebi.ac.uk/europepmc/webservices/rest/MED/"
        + p
        + "/citations?format=json&pageSize=1000",
    )
    ids = sorted(
        {r["id"] for r in D["citationList"]["citation"] if r["source"] == "MED"}
    )

    def batches():
        for i in range(0, len(ids), 25):
            q = (
                "SRC:MED AND ("
                + " OR ".join("EXT_ID:" + p for p in ids[i : i + 25])
                + ")"
            )
            yield from fetch(
                "batch" + str(i) + ".json",
                "https://www.ebi.ac.uk/europepmc/webservices/rest/search?format=json&pageSize=50&query="
                + urllib.parse.quote(q),
            )["resultList"]["result"]

    papers = list(batches())

    assert len(D["citationList"]["citation"]) == D["hitCount"]
    assert len(papers) == len(ids) and set(ids) == {r["id"] for r in papers}
    if not (b / "coverage.json").exists():
        with ThreadPoolExecutor(5) as pool:
            cov = dict(
                pool.map(
                    lambda r: (r["id"], one(xml, r["id"], meta(r))["status"]), papers
                )
            )
        (b / "coverage.json").write_text(json.dumps(cov))
    cov = json.loads((b / "coverage.json").read_text())
    w = csv.writer(sys.stdout, lineterminator="\n")
    w.writerow(["pmid", "status", "reference", "contexts", "near_068", "xml_sha256"])
    for r in sorted(papers, key=lambda r: int(r["id"])):
        i = r["id"]
        if cov[i] != "matched":
            w.writerow([i, cov[i], "", "", "", ""])
            continue
        raw = gzip.decompress((xml / (i + ".xml.gz")).read_bytes())
        a = validate(raw, i, meta(r))
        refs = labels(a)
        matching = [
            rid
            for rid, n in refs.items()
            if any(
                (v.text or "").lower() in ["26703860", "10.1093/cid/civ1199"]
                for v in n.findall(".//pub-id")
            )
        ]
        if len(matching) != 1:
            w.writerow([i, "unresolved", "", "", "", sha256(raw).hexdigest()])
            continue
        k = matching[0]
        vs = paths(a, refs)[k]
        w.writerow(
            [
                i,
                "joined",
                k,
                len(vs),
                sum(
                    bool(re.search(r"(?<!\d)0?[.,]68(?!\d)", x["excerpt"])) for x in vs
                ),
                sha256(raw).hexdigest(),
            ]
        )


if __name__ == "__main__":
    run(Path(sys.argv[1]))

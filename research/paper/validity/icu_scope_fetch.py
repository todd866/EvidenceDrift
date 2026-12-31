"""Rebuild the forward citation ledger from a snapshot or a fresh cache."""

import csv
import gzip
import json
import sys
import urllib.parse
import urllib.request as u
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
from pathlib import Path

from evaluation.citation_fetch import one, validate
from evaluation.citation_paths import labels, paths


def run(t):
    xml = t / "xml"
    xml.mkdir(exist_ok=True, parents=True)

    def meta(r):
        return {"pmc": r.get("pmcid"), "doi": r.get("doi"), "seeds": [], "types": []}

    b = t / "icu-scope"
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

    seeds = ["28024740", "30982631", "39234229", "40663137"]
    sources = {
        p: json.loads((b / (p + "-cites.json")).read_text())["citationList"]["citation"]
        for p in seeds
    }
    ids = sorted(
        {r["id"] for rs in sources.values() for r in rs if r["source"] == "MED"}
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

    prior = fetch(
        "early.json",
        "https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=PMC6734471&format=json",
    )["resultList"]["result"]
    (previous,) = [
        r for r in prior if r.get("pmcid") == "PMC6734471" and r.get("id") == "31516211"
    ]
    if one(xml, "31516211", meta(previous))["status"] != "matched":
        raise ValueError("prior guideline unavailable")
    for p in seeds + ["29025194", "26947523"]:
        med(p)
    for p in seeds:
        if json.loads((b / (p + "-cites.json")).read_text())["hitCount"] != len(
            sources[p]
        ):
            raise ValueError("incomplete citation frame")
    with ThreadPoolExecutor(4) as pool:
        list(pool.map(lambda r: one(xml, r["id"], meta(r)), papers))
    w = csv.writer(sys.stdout, lineterminator="\n")
    w.writerow(["target", "citing", "status", "rid", "contexts", "xml_sha256"])
    mapping = {r["id"]: r for r in papers}
    for p in seeds:
        for r in sources[p]:
            if r["source"] != "MED":
                continue
            i = r["id"]
            f = xml / (i + ".xml.gz")
            if not f.exists():
                w.writerow(
                    [
                        p,
                        i,
                        "unavailable" if mapping[i].get("pmcid") else "no_pmc",
                        "",
                        "",
                        "",
                    ]
                )
                continue
            raw = gzip.decompress(f.read_bytes())
            a = validate(raw, i, meta(mapping[i]))
            refs = labels(a)
            keys = [
                rid
                for rid, v in refs.items()
                if any(
                    (n.get("pub-id-type") == "pmid" and n.text == p)
                    or (
                        n.get("pub-id-type") == "doi"
                        and (n.text or "").lower() == med(p)["doi"].lower()
                    )
                    for n in v.findall(".//pub-id")
                )
            ]
            w.writerow(
                [
                    p,
                    i,
                    "join" if len(keys) == 1 else "unresolved",
                    " ".join(keys),
                    len(paths(a, refs)[keys[0]]) if len(keys) == 1 else "",
                    sha256(raw).hexdigest(),
                ]
            )


if __name__ == "__main__":
    run(Path(sys.argv[1]))

"""Read an archived Europe PMC MED citations response, MED search result,
and locally available JATS files. Only emit structural links, never full texts.
"""

import csv
import json
import sys
import xml.etree.ElementTree as et
from pathlib import Path

SEED = "22902009"
DOI = "10.1186/1752-2897-6-9"


def context(root, seed=SEED, doi=DOI, title="calculating trauma triage precision"):
    ids = set()
    for ref in root.iter("ref"):
        text = " ".join("".join(ref.itertext()).lower().split())
        if (
            doi in text
            or title in text
            or any(
                n.get("pub-id-type") == "pmid" and n.text == seed
                for n in ref.iter("pub-id")
            )
        ) and ref.get("id"):
            ids.add(ref.get("id"))
    body = root.find("body")
    if body is None:
        raise ValueError("missing body")
    cites = sum(bool(set(x.get("rid", "").split()) & ids) for x in body.iter("xref"))
    return " ".join(sorted(ids)), cites


def read(folder):
    source = json.loads((folder / "citations.json").read_text())
    cited = source["citationList"]["citation"]
    records = json.loads((folder / "citing-ids.json").read_text())["resultList"][
        "result"
    ]
    lookup = {item["id"]: item for item in records}
    if not (
        len(cited)
        == source["hitCount"]
        == len(records)
        == len(lookup)
        == len({c["id"] for c in cited})
        and all(r["source"] == "MED" for r in cited + records)
    ):
        raise ValueError("Check completeness/deduplication before proceeding")
    for row in sorted(cited, key=lambda r: r["id"]):
        m = lookup[row["id"]]
        pmc = m.get("pmcid", "")
        f = folder / (pmc + ".xml")
        state = "no_pmc_id" if not pmc else "xml_unavailable"
        anchors, mentions = "", ""
        if pmc and f.exists():
            root = et.parse(f)
            if row["id"] not in [
                x.text
                for x in root.iter("article-id")
                if x.get("pub-id-type") == "pmid"
            ]:
                raise ValueError(f)
            anchors, mentions = context(root)
            state = (
                "body_link"
                if mentions
                else ("reference_only" if anchors else "unresolved")
            )
        yield [
            SEED,
            row["id"],
            row["pubYear"],
            pmc,
            m.get("doi", ""),
            state,
            anchors,
            mentions,
        ]


if __name__ == "__main__":
    out = csv.writer(sys.stdout, lineterminator="\n")
    out.writerow(
        [
            "seed_pmid",
            "citing_pmid",
            "year",
            "pmcid",
            "doi",
            "xml_status",
            "ref_id",
            "explicit_xrefs",
        ]
    )
    out.writerows(read(Path(sys.argv[1])))

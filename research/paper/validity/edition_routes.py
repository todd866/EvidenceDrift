"""Compare article-level index links and per-reference identifiers without inferring intent."""

import csv
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

from evaluation.citation_paths import labels
from evaluation.edition_join import catalogue, check
from icu_editions import records

OLD = "22972110"
NEW = "29025194"
TARGET = "10.1002/14651858.cd007498.pub3"


def load(file):
    return json.loads(file.read_text())


def run(folder, ledger=None):
    lookup = catalogue(load(folder / "icu-catalog.json").values())
    links = defaultdict(set)
    for p in (OLD, NEW):
        for r in load(folder / f"ver-{p}.json"):
            if r["source"] == "MED":
                links[r["id"]].add(p)
    by_prefix = Counter()
    controls = Counter()
    out = []
    entries = []
    n = 0
    for q, frame, state, a in records(folder):
        if a is None:
            continue
        p = q[4:]
        prefix = (
            a.findtext('./front/article-meta/article-id[@pub-id-type="doi"]') or ""
        ).split("/")[0]
        rows = [(k, check(r, lookup)) for k, r in labels(a).items()]
        target = [
            (k, row)
            for k, row in rows
            if row and row.get("doi") == TARGET and row.get("years") == ["2017"]
        ]
        if not target:
            continue
        n += 1
        for k, row in rows:
            if row and row.get("doi") and "cd007498" not in row["doi"]:
                controls[row["status"]] += 1
        for k, row in target:
            ids = row["resolved"]
            if set(ids) != {"doi", "pmid", "pmcid"} or ids["doi"] != NEW:
                raise ValueError(f"reassess incomplete mapping {p}")
            by_prefix[prefix == "10.3390", row["status"]] += 1
            entry = {
                "citing_pmid": p,
                "ref": k,
                "prefix": prefix,
                "doi_pmid": ids["doi"],
                "xml_pmid": ids["pmid"],
                "pmcid_pmid": ids["pmcid"],
                "epmc_links": "|".join(sorted(links[p])),
                "crossref_family_dois": "unchecked",
                "xml_sha256": load(folder / "xml" / f"{p}.json")["sha256"],
            }
            entries.append(entry)
            if row["status"] != "conflict":
                continue
            if ids["pmid"] != OLD or ids["pmcid"] != OLD:
                raise ValueError("new conflict type")
            refs = load(folder / "ver-index" / f"{p}.json")["rows"]
            cr = load(folder / "ver-cr" / f"{p}.json")["rows"]
            entry["crossref_family_dois"] = (
                "|".join(sorted({x["DOI"].lower() for x in cr if x.get("DOI")}))
                or "none recovered"
            )
            if {str(x["id"]) for x in refs} != links[p]:
                raise ValueError("index disagreement")
            out.append(
                {
                    "pmid": p,
                    "anchor": k,
                    "prefix": prefix,
                    "graph": sorted(links[p]),
                    "references": sorted({str(x["id"]) for x in refs}),
                    "deposited": sorted({x["DOI"].lower() for x in cr if x.get("DOI")}),
                    "xml_hash": load(folder / "xml" / f"{p}.json")["sha256"],
                }
            )
    print(
        "papers",
        n,
        "references",
        by_prefix,
        "other Cochrane links in these papers",
        controls,
    )
    for key in ("graph", "references", "deposited"):
        print(key, Counter(tuple(r[key]) for r in out))
    if ledger:
        with open(ledger, "w", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=list(entries[0]), lineterminator="\n")
            writer.writeheader()
            writer.writerows(
                sorted(entries, key=lambda r: (r["citing_pmid"], r["ref"]))
            )
    return out


if __name__ == "__main__":
    result = run(Path(sys.argv[1]), sys.argv[3] if len(sys.argv) > 3 else None)
    if len(sys.argv) > 2:
        Path(sys.argv[2]).write_text(
            json.dumps(result, sort_keys=True, indent=2) + "\n"
        )

"""Reconstruct the dated eligibility flow and compare identifiers at the reference level."""

import csv
import gzip
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

from evaluation.citation_fetch import validate
from evaluation.citation_paths import labels
from evaluation.edition_frame import index, reconcile, summary, version


def load(p):
    return json.loads(p.read_text())


def run(t, partial=False):
    base = t / "independent"
    records = [r for f in sorted((base / "catalog").glob("*.json")) for r in load(f)]
    cat = index(records)
    print("catalogue", len(cat[0]), len(cat[1]))
    coverage = load(base / "coverage.json")
    frame = {}
    for f in sorted(base.glob("20??-??-??.json")):
        data = load(f)
        assert data["hitCount"] == len(data["resultList"]["result"])
        for r in data["resultList"]["result"]:
            assert r["firstPublicationDate"] == f.stem and r["id"] not in frame
            frame[r["id"]] = r
    if not partial:
        assert len(frame) == 812 and set(frame) == set(coverage)
    print("frame", len(frame), Counter(coverage.values()))
    rows = []
    for p in sorted(coverage):
        if coverage[p] != "matched":
            continue
        r = frame[p]
        raw = gzip.decompress((t / "xml" / (p + ".xml.gz")).read_bytes())
        a = validate(raw, p, {"pmc": r["pmcid"], "doi": r.get("doi")})
        for k, ref in labels(a).items():
            checked = reconcile(ref, cat)
            if checked is None:
                continue
            rows.append(
                dict(
                    checked,
                    paper=p,
                    ref=k,
                    prefix=r.get("doi", "").lower().split("/")[0],
                    date=r["firstPublicationDate"],
                )
            )
    print("all", len(rows), Counter(r["status"] for r in rows))
    print(summary(rows))
    valid = [r for r in rows if "family" in r]
    implicated = [r for r in rows if r["status"] == "other edition"]
    print(
        "direction",
        Counter(
            (version(r["doi"]) > version(r["pmid_doi"]), r["year_matches"])
            for r in implicated
        ),
    )
    groups = defaultdict(set)
    for r in valid:
        groups[r["family"]].add(r["prefix"] == "10.3390")
    for prefix in (True, False):
        group = [r for r in valid if (r["prefix"] == "10.3390") == prefix]
        print("10.3390", prefix, summary(group))
        print("shared", summary([r for r in group if len(groups[r["family"]]) == 2]))
        print("by year", Counter((r["date"][:4], r["status"]) for r in group))
    if valid:
        with open(base / ("provisional.csv" if partial else "eligible.csv"), "w") as f:
            writer = csv.DictWriter(f, fieldnames=sorted(valid[0]), lineterminator="\n")
            writer.writeheader()
            writer.writerows(valid)


if __name__ == "__main__":
    run(Path(sys.argv[1]), "--partial" in sys.argv)

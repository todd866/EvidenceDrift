"""Compare frozen citation warnings with explicit notice-to-original DOI links."""

import csv
import hashlib
import io
import json
import sys
import zipfile
from collections import Counter, defaultdict
from pathlib import Path

from evaluation.notice_links import doi

SHA = "44cbc30d2c87ceb49cea45af3b916bb2f6f4e57c1cb4c7ca1d47efa21359e854"


def key(value):
    try:
        return doi(value)
    except ValueError:
        return None


def csv_rows(z, name):
    with z.open("data/260513_" + name + ".csv") as f:
        yield from csv.DictReader(io.TextIOWrapper(f, encoding="utf-8-sig", newline=""))


def compare(registry, annulled, clay, edge_file=None):
    targets = defaultdict(set)
    originals = set()
    for row in registry:
        if row["RetractionNature"] != "Retraction":
            continue
        n = key(row["RetractionDOI"])
        d = key(row["OriginalPaperDOI"])
        if d:
            originals.add(d)
        if n and d and n != d:
            targets[n].add(d)
    ann = {d for r in annulled if (d := key(r["DOI"]))}
    links = defaultdict(set)
    bad = set()
    counts = Counter()
    unique = set()
    for row in clay:
        counts["rows"] += 1
        k = key(row["DOI"])
        if not k:
            continue
        unique.add(k)
        if k not in targets and k not in ann:
            continue
        for raw in row["Cited Problematic Papers"].split("•"):
            d = key(raw)
            if d:
                links[k].add(d)
            else:
                bad.add(k)
    counts.update(
        {
            "notice_dois": len(targets),
            "unique_citing": len(unique),
            "notice_in_clay": len(unique & targets.keys()),
            "annulled_citing": len(unique & ann),
            "annulled_citing_outside_1155": sum(
                not k.startswith("10.1155/") for k in unique & ann
            ),
        }
    )
    if edge_file is not None:
        with Path(edge_file).open("w") as out:
            for k in sorted(unique & ann):
                tokens = "".join(
                    "T" if d in targets.get(k, set()) else "O" for d in sorted(links[k])
                )
                if k in bad:
                    tokens += "?"
                if not tokens:
                    raise ValueError("missing references")
                print(tokens, file=out)
    evidence = {}
    for k, refs in links.items():
        hits = refs & targets.get(k, set())
        if not hits:
            continue
        counts["linked_notice"] += 1
        counts["linked_pairs"] += len(hits)
        complete = refs == hits and k not in bad
        counts["only_targets"] += complete
        counts["also_annulled"] += k in ann
        counts["only_and_annulled"] += complete and k in ann
        counts["only_and_annulled_outside_1155"] += (
            complete and k in ann and not k.startswith("10.1155/")
        )
        counts["also_original"] += k in originals
        counts["only_clean_role"] += complete and k not in originals
        counts["only_clean_role_and_annulled"] += (
            complete and k not in originals and k in ann
        )
        evidence[k] = {
            "hits": sorted(hits),
            "other": sorted(refs - hits),
            "incomplete": k in bad,
            "annulled": k in ann,
            "also_original": k in originals,
        }
    return dict(counts), evidence


def check(path):
    with Path(path).open("rb") as f:
        if hashlib.file_digest(f, "sha256").hexdigest() != SHA:
            raise ValueError("unexpected Berlin snapshot")
    return zipfile.ZipFile(path)


def run(path, edge_file=None):
    with check(path) as z:
        return compare(
            csv_rows(z, "rwdb/retraction_watch"),
            csv_rows(z, "pps/annulled"),
            csv_rows(z, "pps/feet_of_clay"),
            edge_file,
        )


if __name__ == "__main__":
    counts, evidence = run(sys.argv[1], sys.argv[3] if len(sys.argv) > 3 else None)
    print(json.dumps(counts, indent=2))
    if len(sys.argv) > 2:
        Path(sys.argv[2]).write_text(json.dumps(evidence, sort_keys=True))

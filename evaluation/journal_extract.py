"""Reduce archived PMDB publication and link tables to disjoint journal cohorts."""

import csv
import gzip
import json
from collections import Counter, defaultdict
from pathlib import Path

from .pmdb_range import hashed
from .pubmed_audit import archive

ARTICLE, EXCLUDED, SEEN, WARNING, RETRACTED, RECENT, EVENT, SINGLE = (
    1 << i for i in range(8)
)
SKIP = {
    b"Editorial",
    b"Published Erratum",
    b"Retraction Notice",
    b"Retraction of Publication",
    b"Expression of Concern",
}
HISTORICAL = {str(y).encode() for y in range(2019, 2024)}
COLUMNS = ("name", "iso", "prior", "recent", "papers", "events", "single")
MAX_PMID = 50_000_000


def copy_rows(path, width):
    with gzip.open(path, "rb") as data:
        for line in data:
            if line == b"\\.\n":
                if data.read(1024).strip() or data.read(1):
                    raise ValueError("extra COPY data")
                return
            fields = line.rstrip(b"\n").split(b"\t")
            if len(fields) != width or not fields[0].isdigit() or int(fields[0]) == 0:
                raise ValueError("invalid COPY row")
            yield fields
    raise ValueError("truncated COPY table")


def reverse(root, v):
    # archive() has already verified the full TSV digest and the table type.
    prior = set()
    with (root / f"v{v}.tsv").open() as f:
        for p, kind, _ in list(csv.reader(f, delimiter="\t"))[1:]:
            if kind in {"RetractionIn", "ExpressionOfConcernIn"}:
                prior.add(int(p))
    return prior


def mark_links(flags, baseline, early, late, reverse_exclusions):
    w, r = baseline
    for p in set(w) | reverse_exclusions:
        flags[p] |= WARNING
    for p in r:
        flags[p] |= RETRACTED
        if p not in early[1]:
            flags[p] |= RECENT
    counts = Counter(i for entries in late[1].values() for i in entries)
    for p, links in late[1].items():
        if p not in r:
            flags[p] |= EVENT
            if all(counts[i] == 1 for i in links):
                flags[p] |= SINGLE


def mark_types(flags, items):
    count = 0
    for pmid, name, uid in items:
        count += 1
        if uid == b"D016428" or name == b"Journal Article":
            flags[int(pmid)] |= ARTICLE
        elif name in SKIP or uid in (b"D016440", b"D000075742", b"D016421"):
            flags[int(pmid)] |= EXCLUDED
    return count


def aggregate(flags, items):
    groups = defaultdict(lambda: [0] * 5)
    stats = Counter()
    for fields in items:
        stats["journal_rows"] += 1
        p = int(fields[0])
        mask = flags[p]
        if mask & SEEN:
            raise ValueError("ambiguous PMID in journal table")
        flags[p] |= SEEN
        year = fields[4]
        if year not in HISTORICAL and year != b"2024":
            if not year.isdigit():
                stats["missing_or_invalid_year"] += 1
            else:
                stats["other_year"] += 1
            continue
        if not mask & ARTICLE or mask & EXCLUDED:
            stats["ineligible_type"] += 1
            continue
        name, iso = fields[1:3]
        if name in (b"", b"\\N"):
            stats["missing_title"] += 1
            continue
        if iso in (b"", b"\\N"):
            iso = b""
            stats["no_iso"] += 1
        row = groups[name, iso]
        if year != b"2024":
            row[0] += 1
            row[1] += int(bool(mask & RECENT))
            stats["prior"] += 1
        elif mask & (WARNING | RETRACTED):
            stats["prior_notice"] += 1
        else:
            row[2] += 1
            row[3] += int(bool(mask & EVENT))
            row[4] += int(bool(mask & SINGLE))
            stats["papers"] += 1
    return groups, stats


def extract(root):
    data = bytearray(MAX_PMID)
    versions = {v: archive(root, v) for v in (34, 37, 40)}
    mark_links(data, versions[37], versions[34], versions[40], reverse(root, 37))
    kinds = root / "3718.dat.gz"
    titles = root / "3717.dat.gz"
    if (
        hashed(titles)
        != "b359f52da4416e1bec00b09b631e02861a6664c221d31f47eae90c85d1739a12"
    ):
        raise ValueError("wrong journal archive")
    if (
        hashed(kinds)
        != "1558fe8b835bffb0d7bcfef1dd1e695d8d9a416ec03792aac86fee3a22ec5147"
    ):
        raise ValueError("wrong type archive")
    print("reading archived publication types", flush=True)
    n = mark_types(data, copy_rows(kinds, 3))
    print(n, "publication type rows", flush=True)
    groups, stats = aggregate(data, copy_rows(titles, 11))
    stats["type_rows"] = n
    path = root / "journal_cells.tsv"
    tmp = path.with_suffix(".partial")
    with tmp.open("w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f, delimiter="\t", lineterminator="\n")
        writer.writerow(COLUMNS)
        for (name, iso), counts in sorted(groups.items()):
            writer.writerow([name.decode(), iso.decode(), *counts])
    tmp.replace(path)
    report = {
        "hashes": {p.name: hashed(p) for p in [kinds, titles, path]},
        "flow": stats,
    }
    (root / "journal_flow.json").write_text(
        json.dumps(report, sort_keys=True, indent=2)
    )
    print(report)


if __name__ == "__main__":
    import sys

    extract(Path(sys.argv[1]))

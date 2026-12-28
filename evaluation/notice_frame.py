"""Select separate notice and article DOI pairs from a pinned public edition."""

import csv
from collections import Counter
from datetime import date, datetime
from hashlib import sha256
from io import StringIO
from pathlib import Path

from .notice_links import doi

EDITION = date(2026, 12, 24)
MANIFEST = Path(__file__).with_name("retraction_archive.txt")


def frame(path):
    data = Path(path).read_bytes()
    (entry,) = [
        line.split()
        for line in MANIFEST.read_text().splitlines()
        if line.startswith(f"{EDITION} ")
    ]
    if len(data) != int(entry[-1]) or sha256(data).hexdigest() != entry[-2]:
        raise ValueError("wrong registry snapshot")
    return pairs(csv.DictReader(StringIO(data.decode("utf-8-sig"))))


def pairs(rows):
    records = {}
    counts = Counter()
    seen = set()
    retracted = set()
    for x in rows:
        kind = x["RetractionNature"]
        # A correction is a notice type. Its target can also be the subject
        # of a retraction anywhere in this edition, including an earlier year.
        if kind == "Retraction":
            try:
                retracted.add(doi(x["OriginalPaperDOI"]))
            except ValueError:
                pass
        if kind not in {"Retraction", "Correction"}:
            continue
        stamp = x["RetractionDate"].split()
        if not stamp:
            counts["undated"] += 1
            continue
        day = datetime.strptime(stamp[0], "%m/%d/%Y").date()
        if not date(EDITION.year, 1, 1) <= day <= EDITION:
            continue
        rid = x["Record ID"]
        if not rid or rid in seen:
            raise ValueError("invalid or duplicate record ID")
        seen.add(rid)
        counts[kind + "_input"] += 1
        try:
            n = doi(x["RetractionDOI"])
            a = doi(x["OriginalPaperDOI"])
        except ValueError:
            counts[kind + "_missing_or_invalid"] += 1
            continue
        if a == n:
            counts[kind + "_same"] += 1
            continue
        key = (kind, n, a)
        rec = records.setdefault(
            key,
            {
                "kind": kind,
                "notice": n,
                "target": a,
                "health": False,
                "ids": [],
                "notice_pmids": [],
                "target_pmids": [],
            },
        )
        rec["health"] |= "(HSC)" in x["Subject"]
        rec["ids"].append(rid)
        for field, source in [
            ("notice_pmids", "RetractionPubMedID"),
            ("target_pmids", "OriginalPaperPubMedID"),
        ]:
            number = x[source].strip()
            if (
                number.isascii()
                and number.isdigit()
                and int(number) > 0
                and number not in rec[field]
            ):
                rec[field].append(number)
    for r in records.values():
        r["also_retracted"] = r["kind"] == "Correction" and r["target"] in retracted
    return dict(counts), [records[k] for k in sorted(records)]

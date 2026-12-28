"""Compare a date filter applied to two editions of the same registry.

This counts retraction records by original DOI. It never assigns a
publication, a person or a treatment a validity score. A retraction
notice remains a historical event even if a reinstatement also exists.
"""

import csv
import itertools
import json
import re
from collections import Counter, defaultdict
from dataclasses import dataclass, field
from datetime import UTC, date, datetime
from hashlib import sha256
from io import StringIO
from pathlib import Path

from .notice_links import doi

MANIFEST = Path(__file__).with_name("retraction_archive.txt")
COLUMNS = {
    "Record ID",
    "RetractionDate",
    "RetractionNature",
    "OriginalPaperDOI",
    "Subject",
    "OriginalPaperPubMedID",
}
TYPES = {"Retraction", "Expression of concern", "Correction", "Reinstatement"}


@dataclass
class Archive:
    day: date
    # One target can have several notices. Do not keep authors or titles.
    earliest: dict = field(default_factory=dict)
    records: dict = field(default_factory=lambda: defaultdict(set))
    dates: dict = field(default_factory=dict)
    ids: set = field(default_factory=set)
    pmids: dict = field(default_factory=lambda: defaultdict(set))
    pmid_index: set = field(default_factory=set)
    health: set = field(default_factory=set)
    counts: Counter = field(default_factory=Counter)
    warnings: list = field(default_factory=list)
    sources: dict = field(default_factory=dict)

    def eligible(self, cutoff):
        if cutoff > self.day:
            raise ValueError("cutoff after archive")
        return {k for k, notice in self.earliest.items() if notice <= cutoff}


def parse(day, stream, *, focus=None):
    out = Archive(day)
    reader = csv.DictReader(stream, strict=True)
    # One February 2025 edition omits the space in this header.
    if reader.fieldnames and "RecordID" in reader.fieldnames:
        reader.fieldnames = [
            "Record ID" if k == "RecordID" else k for k in reader.fieldnames
        ]
    if (
        not reader.fieldnames
        or not COLUMNS.issubset(reader.fieldnames)
        or len(reader.fieldnames) != len(set(reader.fieldnames))
    ):
        raise ValueError("missing or repeated field")
    for row in reader:
        if None in row or any(v is None for v in row.values()):
            raise ValueError("wrong column count")
        if focus is not None:
            try:
                key = doi(row["OriginalPaperDOI"])
            except ValueError:
                continue
            if key not in focus:
                continue
        if not any(v.strip() for v in row.values()):
            out.counts["blank"] += 1
            continue
        rid = row["Record ID"].strip()
        kind = row["RetractionNature"].strip()
        if kind not in TYPES or not rid or rid in out.ids:
            raise ValueError("unknown kind or missing/duplicate record ID")
        out.ids.add(rid)
        out.counts[kind] += 1
        if kind == "Reinstatement":
            continue
        pmid = row["OriginalPaperPubMedID"].strip()
        if pmid.isascii() and pmid.isdigit() and int(pmid) > 0:
            if kind == "Retraction":
                out.pmid_index.add(pmid)
        else:
            pmid = ""
        raw = row["OriginalPaperDOI"].strip()
        try:
            key = doi(raw)
        except ValueError:
            issue = (
                "missing_doi" if raw.lower() in ("", "unavailable") else "invalid_doi"
            )
            if kind == "Retraction":
                out.counts[issue] += 1
                continue
            out.counts[kind + "_" + issue] += 1
            key = None
        when = row["RetractionDate"].split()
        if not when or not re.fullmatch(r"\d{1,2}/\d{1,2}/\d{4}", when[0]):
            raise ValueError("invalid notice date")
        m, d, y = map(int, when[0].split("/"))
        event = date(y, m, d)
        if kind != "Retraction":
            out.warnings.append((kind, event, key, rid, pmid))
            out.sources[rid] = (
                row.get("Journal", "").strip(),
                row.get("RetractionPubMedID", "").strip(),
                row.get("RetractionDOI", "").strip().lower(),
            )
            continue
        out.earliest[key] = min(event, out.earliest.get(key, event))
        out.records[key].add(rid)
        out.dates[rid] = event
        if pmid:
            out.pmids[key].add(pmid)
        if "(HSC)" in row["Subject"]:
            out.health.add(key)
    if not out.ids and focus is None:
        raise ValueError("empty archive")
    return out


def replay(earlier, later):
    """A retraction-only query at the earlier cutoff, using two files."""
    t = earlier.day
    if t >= later.day:
        raise ValueError("need a strictly later archive")
    then = earlier.eligible(t)
    hindsight = later.eligible(t)
    extra = hindsight - then
    absent = extra - earlier.earliest.keys()
    # These two checks are conservative. Any shared ID might indicate a
    # changed row, or a paper previously recorded under a different DOI.
    same_id = {k for k in absent if later.records[k] & earlier.ids}
    same_pmid = {k for k in absent if later.pmids.get(k, set()) & earlier.pmid_index}
    clean = absent - same_id - same_pmid

    def aged(keys, days):
        return {k for k in keys if (t - later.earliest[k]).days >= days}

    def breakdown(keys):
        return {
            "targets": len(keys),
            "health": len(keys & later.health),
            "without_id_or_pmid_match": len(keys & clean),
        }

    return {
        "cutoff": t.isoformat(),
        "replayed_from": later.day.isoformat(),
        "archive": len(then),
        "reconstructed": len(hindsight),
        "both": len(then & hindsight),
        "archive_only": len(then - hindsight),
        "later_only": len(extra),
        "later_only_with_existing_doi": len(extra - absent),
        "absent_by_doi": breakdown(absent),
        "absent_90d": breakdown(aged(absent, 90)),
        "absent_365d": breakdown(aged(absent, 365)),
        "prior_record_id": len(same_id),
        "prior_retraction_pmid": len(same_pmid),
        "prior_both_keys": len(same_id & same_pmid),
    }


def editions(folder, manifest=MANIFEST):
    previous = None
    for line in Path(manifest).read_text(encoding="utf-8").splitlines():
        name, stamp, revision, digest, size = line.split()
        day = date.fromisoformat(name)
        when = datetime.fromisoformat(stamp)
        if (
            name != day.isoformat()
            or when.tzinfo != UTC
            or when.date() != day
            or not re.fullmatch(r"[0-9a-f]{40}", revision)
            or (previous and previous >= day)
        ):
            raise ValueError("invalid archive sequence")
        previous = day
        data = (Path(folder) / (name + ".csv")).read_bytes()
        if len(data) != int(size) or sha256(data).hexdigest() != digest:
            raise ValueError("unexpected archive contents")
        yield parse(day, StringIO(data.decode("utf-8-sig"), newline=""))


def evaluate(archives):
    group = list(archives)
    if len(group) < 2 or any(a.day >= b.day for a, b in itertools.pairwise(group)):
        raise ValueError("need ordered editions")
    return {
        "editions": {
            a.day.isoformat(): {
                **a.counts,
                "unique_retraction_dois": len(a.earliest),
                "future_dated": len(a.earliest) - len(a.eligible(a.day)),
            }
            for a in group
        },
        "as_of_last": [replay(x, group[-1]) for x in group[:-1]],
        "consecutive": [replay(a, b) for a, b in itertools.pairwise(group)],
    }


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    print(
        json.dumps(
            evaluate(editions(parser.parse_args().folder)), indent=2, sort_keys=True
        )
    )

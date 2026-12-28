"""Compare present-day PubMed XML, frozen PMDB links and archived registry editions.

The folder contains the collector index, its gzip files and verified PMDB
TSVs with sidecars. Its parent holds the Retraction Watch editions.
"""

import csv
import gzip
import json
from collections import Counter
from datetime import date
from hashlib import sha256
from pathlib import Path
from xml.etree import ElementTree as ET

from .pubmed_pairs import CONCERN, RETRACTION, article, cohort, frozen, paired, replay
from .retraction_history import editions
from .warning_replay import CONCERN as RW_CONCERN
from .warning_replay import warning_set


def checked(path, digest):
    raw = path.read_bytes()
    if sha256(raw).hexdigest() != digest:
        raise ValueError("snapshot changed")
    return raw


def load(root):
    manifest = json.loads((root / "index.json").read_bytes())
    frames = manifest["batches"]
    if set(frames) != {"concerns", "neighborhood", "retractions_and_reverse"}:
        raise ValueError("incomplete collection")
    data = {}
    report = {}
    for phase, files in frames.items():
        seen = set()
        missing = set()
        books = 0
        for f in files:
            raw = checked(root / f["file"], f["sha256"])
            batch = set()
            for x in ET.fromstring(gzip.decompress(raw)):
                if x.tag == "PubmedBookArticle":
                    books += 1
                    p = int(x.findtext("BookDocument/PMID"))
                else:
                    a = article(x)
                    p = a.pmid
                    if data.setdefault(p, a) != a:
                        raise ValueError("inconsistent article between batches")
                if p in batch:
                    raise ValueError("duplicate PMID")
                batch.add(p)
            gap = set(f["missing"])
            if (
                gap & batch
                or gap | batch != set(f["requested"])
                or seen & set(f["requested"])
            ):
                raise ValueError("batch coverage mismatch")
            seen.update(f["requested"])
            missing.update(gap)
        report[phase] = {
            "requested": len(seen),
            "missing": len(missing),
            "books": books,
        }
    queries = []
    for q in manifest["queries"]:
        raw = checked(root / q["file"], q["sha256"])
        ids = set(map(int, json.loads(gzip.decompress(raw))["esearchresult"]["idlist"]))
        if len(ids) != q["count"]:
            raise ValueError("search count mismatch")
        queries.append(ids)
    if len(queries) != 4 or (set.union(*queries) - data.keys()):
        raise ValueError("incomplete search frame")
    for keys, kind in ((queries[0], CONCERN), (set.union(*queries[1:]), RETRACTION)):
        if any(kind not in data[p].types for p in keys):
            raise ValueError("publication type discordance")
    report["unique_articles"] = len(data)
    return data, report


def archive(root, v):
    path = root / f"v{v}.tsv"
    meta = json.loads(path.with_suffix(".tsv.json").read_bytes())
    members = Path(__file__).with_name("pmdb_members.txt").read_text().splitlines()
    expected = [line.split() for line in members if line.split()[0] == str(v)]
    if (
        expected
        != [
            [
                str(v),
                meta["url"],
                str(meta["offset"]),
                str(meta["length"]),
                Path(meta["member"]).name,
                meta["compressed_sha256"],
                meta["tsv_sha256"],
            ]
        ]
        or str(v) != meta["version"]
    ):
        raise ValueError("wrong edition")
    buf = checked(path, meta["tsv_sha256"])
    lines = csv.reader(buf.decode().splitlines(), delimiter="\t")
    if next(lines) != ["pmid", "ref_type", "ref_pmid"]:
        raise ValueError("wrong columns")
    rows = [(int(p), k, int(q)) for p, k, q in lines]
    if Counter(k for _, k, _ in rows) != meta["links"]:
        raise ValueError("incomplete extract")
    return frozen(rows)


def summary(records, c):
    t = c.targets
    hit = t & c.events
    pool = t - set(c.pairs)

    def size(keys, links):
        freq = Counter(n for p in keys for n in links[p])
        return {"notices": len(freq), "max_targets": max(freq.values(), default=0)}

    return {
        "raw": len(c.warnings),
        "excluded": c.excluded,
        "targets": len(t),
        "events": len(hit),
        "warnings": size(t, c.warnings),
        "outcomes": size(hit, c.outcomes),
        "reverse_warning_absent": sum(
            ("ExpressionOfConcernIn", n) not in records[p].links
            for p in t
            for n in c.warnings[p]
        ),
        "reverse_event_absent": sum(
            ("RetractionIn", n) not in records[p].links
            for p in hit
            for n in c.outcomes[p]
        ),
        "matchable": sum(records[p].matchable() for p in t),
        "unpaired": len(pool),
        "unpaired_events": len(pool & hit),
        "paired": paired(records, c.pairs, c.events),
    }


def confirm(records, c, early, late):
    w, r = early
    rr = late[1]
    exact = {p for p in c.targets if p not in r and w.get(p, set()) & c.warnings[p]}
    new = rr.keys() - r.keys()
    pairs = {
        p: q for p, q in c.pairs.items() if p in exact and q not in w and q not in r
    }
    return {
        "exact_warning": len(exact),
        "new_retraction": len(new & exact),
        "same_event": sum(
            bool(rr.get(p, set()) & c.outcomes[p]) for p in exact & c.events
        ),
        "paired": paired(records, pairs, new),
    }


def registry(records, c, archives):
    """Measure warning coverage conditional on a separately ascertained outcome."""
    t = date(2024, 12, 31)

    def keys(pmids):
        return {records[p].doi for p in pmids if records[p].doi}

    all_dois = keys(c.targets)
    hits = keys(c.targets & c.events)
    a, b = archives[0], archives[-1]
    if a.day != t or b.day <= date(2025, 12, 31):
        raise ValueError("wrong comparison dates")

    def known(ed):
        return warning_set(ed, RW_CONCERN, t, 365) - ed.eligible(t)

    orig, updated = known(a), known(b)
    absent = all_dois - orig
    journals = {records[p].doi: records[p].journal for p in c.targets if records[p].doi}

    def group(pool):
        return {
            "n": len(pool),
            "events": len(pool & hits),
            "in_first": len(pool & orig),
            "in_last": len(pool & updated),
            "editions": [len(pool & known(ed)) for ed in archives],
        }

    common = {journals[d] for d in absent & hits} & {
        journals[d] for d in absent - hits
    } - {""}
    support = {d for d in absent if journals[d] in common}
    strata = [{d for d in support if journals[d] == j} for j in sorted(common)]
    margins = [
        len(s & hits & updated) * len(s - hits)
        - len((s - hits) & updated) * len(s & hits)
        for s in strata
    ]

    def previously_seen(ed):
        return {key for kind, _, key, _, _ in ed.warnings if kind == RW_CONCERN and key}

    def captured(ed):
        ids = {pmid for kind, _, _, _, pmid in ed.warnings if kind == RW_CONCERN}
        dois = previously_seen(ed)
        return sum(
            str(p) in ids or records[p].doi in dois for p in c.targets & c.events
        )

    return {
        "event_any_date_doi_or_pmid": [captured(a), captured(b)],
        "absent_already_any_date_doi": len(absent & previously_seen(a)),
        "strict_events_already_any_date": len(absent & hits & previously_seen(a)),
        "events_missing_doi": sum(not records[p].doi for p in c.targets & c.events),
        "journal_signs": {
            "higher": sum(x > 0 for x in margins),
            "equal": margins.count(0),
            "lower": sum(x < 0 for x in margins),
        },
        "missing_doi": sum(not records[p].doi for p in c.targets),
        "distinct": len(all_dois),
        "conflicting_outcome_dois": len(all_dois & hits & keys(c.targets - c.events)),
        "shared_first": group(all_dois & orig),
        "only_first": len(orig - all_dois),
        "only_latest": len(updated - all_dois),
        "absent_event": group(absent & hits),
        "absent_other": group(absent - hits),
        "common_journals": len(common),
        "supported_event": group(support & hits),
        "supported_other": group(support - hits),
    }


def audit(root):
    data, report = load(root)
    hist = {v: archive(root, v) for v in (34, 36, 37, 40)}
    out = {
        "collection": report,
        "frozen": {str(v): replay(hist[v], hist[40]) for v in (34, 36, 37)},
    }
    for y in (2023, 2024):
        base = cohort(data, y, "created")
        for clock in ("created", "entered"):
            c = base if clock == "created" else cohort(data, y, clock)
            out[f"{y}_{clock}"] = summary(data, c)
            if clock == "entered":
                out[f"{y}_clock_changes"] = {
                    "target_symmetric_difference": len(base.targets ^ c.targets),
                    "pairs_replaced_or_removed": len(
                        set(base.pairs.items()) - set(c.pairs.items())
                    ),
                }
            if y == 2024 and clock == "created":
                out["confirmed"] = confirm(data, c, hist[37], hist[40])
                out["coverage"] = registry(data, c, list(editions(root.parent)))
                out["exact_by_september"] = confirm(data, c, hist[36], hist[40])
                out["event_notice_issue_year"] = dict(
                    Counter(
                        str(data[n].year)
                        for p in c.targets & c.events
                        for n in c.outcomes[p]
                    )
                )
                out["event_warning_journals"] = len(
                    {data[p].journal for p in c.targets & c.events}
                )
                out["event_journal_max"] = max(
                    Counter(data[p].journal for p in c.targets & c.events).values(),
                    default=0,
                )
    return out


if __name__ == "__main__":
    import sys

    print(json.dumps(audit(Path(sys.argv[1])), indent=2, sort_keys=True))

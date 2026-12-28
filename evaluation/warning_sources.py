"""Did a different index record the warning before the historical cutoff?

Use current NLM PubMed XML and its publication-history fields as a cross-check.
This cannot establish the exact contents of a historical PubMed result.
"""

import itertools
import xml.etree.ElementTree as ET
from collections import Counter
from datetime import date

from .warning_replay import CONCERN, warning_set


def pubmed_entries(paths):
    entries = {}
    for path in paths:
        root = ET.parse(path)
        if root.getroot().tag != "PubmedArticleSet" or root.find("ERROR") is not None:
            raise ValueError("invalid PubMed response")
        for a in root.findall("PubmedArticle"):
            pmid = a.findtext("MedlineCitation/PMID")
            issued = a.find("PubmedData/History/PubMedPubDate[@PubStatus='pubmed']")
            if not pmid or pmid in entries or issued is None:
                raise ValueError("missing or duplicate PubMed entry")
            stamp = date(*(int(issued.findtext(x)) for x in ("Year", "Month", "Day")))
            ref = a.findtext("PubmedData/ArticleIdList/ArticleId[@IdType='doi']", "")
            targets = sorted(
                {
                    r.findtext("PMID")
                    for r in a.findall(
                        ".//CommentsCorrections[@RefType='ExpressionOfConcernFor']"
                    )
                    if r.findtext("PMID")
                }
            )
            entries[pmid] = [stamp.isoformat(), ref.strip().lower(), targets]
    return entries


def timing(files):
    """Compare first appearance on a sparse observation grid.

    A tie means both were observed by the same sampled edition. No
    interpolation or assumption that records persist between captures.
    """
    a = list(files)
    if len(a) < 2 or any(x.day >= y.day for x, y in itertools.pairwise(a)):
        raise ValueError("need strictly increasing editions")
    t = a[0].day
    h = date(2025, 12, 31)
    if t != date(2024, 12, 31) or a[-1].day <= h:
        raise ValueError("expected 2024 year end and a post-2025 outcome edition")
    hits = warning_set(a[-1], CONCERN, t, 365) & (a[-1].eligible(h) - a[-1].eligible(t))
    first_warning = {}
    first_retraction = {}
    for f in a:
        for k in hits & warning_set(f, CONCERN, t, 365):
            first_warning.setdefault(k, f.day.isoformat())
        for k in hits & f.earliest.keys():
            first_retraction.setdefault(k, f.day.isoformat())
    x = Counter((first_warning[k], first_retraction[k]) for k in hits)
    return {
        "targets": len(hits),
        "warning_first": sum(n for (w, r), n in x.items() if w < r),
        "retraction_first": sum(n for (w, r), n in x.items() if r < w),
        "same_edition": sum(n for (w, r), n in x.items() if r == w),
        "observed_pairs": [[w, r, n] for (w, r), n in sorted(x.items())],
    }


def check(initial, latest, entries):
    t = initial.day
    h = date(2025, 12, 31)
    if t != date(2024, 12, 31) or latest.day <= h:
        raise ValueError("expected 2024 year end and a post-2025 outcome edition")
    base = warning_set(initial, CONCERN, t, 365) - initial.eligible(t)
    cohort = warning_set(latest, CONCERN, t, 365) - latest.eligible(t)
    if base - cohort:
        raise ValueError("expected nested sets for the reference editions")
    added = cohort - base
    outcomes = latest.eligible(h) - latest.eligible(t)
    # Count targets, never XML records. One matching notice is sufficient.
    journals = {}
    ids = set()
    indexed, linked, early, strict = set(), set(), set(), set()
    for kind, when, key, rid, original in latest.warnings:
        if key not in cohort or kind != CONCERN or not 0 <= (t - when).days < 365:
            continue
        journal, p, notice = latest.sources[rid]
        if not journal or journals.setdefault(key, journal) != journal:
            raise ValueError("ambiguous warning journal")
        if not p.isdigit() or not int(p):
            continue
        ids.add(p)
        if p not in entries:
            raise ValueError("missing notice XML")
        stamp, ref, targets = entries[p]
        indexed.add(key)
        before = date.fromisoformat(stamp) <= t
        if before:
            early.add(key)
        if ref and ref == notice and original and original in targets:
            linked.add(key)
            if before:
                strict.add(key)
    if ids != set(entries):
        raise ValueError("wrong PubMed coverage")

    def summary(keys):
        sizes = Counter(journals[k] for k in sorted(keys))
        leaders = sizes.most_common(2)
        return {
            "dois": len(keys),
            "journals": len(sizes),
            "largest": leaders,
            "indexed": len(keys & indexed),
            "matching_notice_and_target": len(keys & linked),
            "entry_by_cutoff": len(keys & early),
            "strict_by_cutoff": len(keys & strict),
        }

    def drop_one(keys):
        count = Counter(journals[k] for k in keys)
        hits = Counter(journals[k] for k in keys & outcomes)
        pairs = [
            [sum(hits.values()) - hits[j], len(keys) - v]
            for j, v in sorted(count.items())
            if v < len(keys)
        ]
        if not pairs:
            return None

        def rate(x):
            return x[0] / x[1]

        return [min(pairs, key=rate), max(pairs, key=rate)]

    return {
        "base": summary(base),
        "added": summary(added),
        "added_followed_by_retraction": summary(added & outcomes),
        "all": summary(cohort),
        "drop_one_journal_added": drop_one(added),
        "drop_one_journal_all": drop_one(cohort),
    }


def notice_pmids(initial, latest):
    """Identifiers for a current PubMed history check, selected from the later file."""
    t = initial.day
    cohort = warning_set(latest, CONCERN, t, 365) - latest.eligible(t)
    ids = set()
    for kind, when, key, rid, _ in latest.warnings:
        if key in cohort and kind == CONCERN and 0 <= (t - when).days < 365:
            p = latest.sources[rid][1]
            if p.isdigit() and int(p):
                ids.add(p)
    return sorted(ids)


if __name__ == "__main__":
    import argparse
    import json
    from pathlib import Path

    from .retraction_history import editions

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    parser.add_argument("pubmed_xml", type=Path, nargs="*")
    args = parser.parse_args()
    files = list(editions(args.folder))
    result = {
        "timing": timing(files),
        "notice_pmids": notice_pmids(files[0], files[-1]),
    }
    if args.pubmed_xml:
        result["coverage"] = check(files[0], files[-1], pubmed_entries(args.pubmed_xml))
    print(json.dumps(result, indent=2))

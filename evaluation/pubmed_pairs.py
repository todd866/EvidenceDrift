"""Follow linked PubMed notices. Current XML dates and frozen links are distinct evidence."""

import re
from collections import Counter, defaultdict
from dataclasses import dataclass
from datetime import date

from .notice_links import doi

CONCERN = "Expression of Concern"
RETRACTION = "Retraction Notice"
EXCLUDED = {
    CONCERN,
    RETRACTION,
    "Retraction of Publication",
    "Editorial",
    "Published Erratum",
}
LINKS = {
    "ExpressionOfConcernFor",
    "ExpressionOfConcernIn",
    "RetractionOf",
    "RetractionIn",
}


@dataclass(frozen=True)
class Article:
    pmid: int
    created: date | None
    entered: date | None
    journal: str
    year: int | None
    types: frozenset[str]
    doi: str | None = None
    links: frozenset[tuple[str, int]] = frozenset()

    def matchable(self):
        return bool(
            self.journal
            and self.year
            and "Journal Article" in self.types
            and not EXCLUDED & self.types
        )


def article(xml):
    citation = xml.find("MedlineCitation")
    if citation is None:
        raise ValueError("expected a PubmedArticle")

    def stamp(status):
        nodes = xml.findall(f"PubmedData/History/PubMedPubDate[@PubStatus='{status}']")
        if not nodes:
            return None
        dates = {
            date(*(int(node.findtext(k)) for k in ("Year", "Month", "Day")))
            for node in nodes
        }
        if len(dates) != 1:
            raise ValueError("conflicting history dates")
        return dates.pop()

    pd = "Article/Journal/JournalIssue/PubDate/"
    match = re.search(
        r"\b[12]\d{3}\b",
        citation.findtext(pd + "Year") or citation.findtext(pd + "MedlineDate") or "",
    )
    ds = set()
    for item in xml.findall("PubmedData/ArticleIdList/ArticleId[@IdType='doi']"):
        try:
            ds.add(doi(item.text))
        except ValueError:
            continue
    types = frozenset(
        {"D016440": RETRACTION, "D000075742": CONCERN}.get(t.get("UI"), t.text)
        for t in citation.findall("Article/PublicationTypeList/PublicationType")
    )
    links = frozenset(
        (node.get("RefType"), int(node.findtext("PMID")))
        for node in citation.findall("CommentsCorrectionsList/CommentsCorrections")
        if node.get("RefType") in LINKS and node.findtext("PMID")
    )
    return Article(
        int(citation.findtext("PMID")),
        stamp("entrez"),
        stamp("pubmed"),
        citation.findtext("MedlineJournalInfo/NlmUniqueID") or "",
        int(match[0]) if match else None,
        types,
        ds.pop() if len(ds) == 1 else None,
        links,
    )


@dataclass
class Cohort:
    warnings: dict[int, set[int]]
    outcomes: dict[int, set[int]]
    targets: set[int]
    events: set[int]
    pairs: dict[int, int]
    uncertain: set[int]
    excluded: Counter


def cohort(records, year, clock="created"):
    """Count outcomes from forward links only. Allow reverse evidence of prior notices."""
    if clock not in {"created", "entered"}:
        raise ValueError("unknown date field")
    start = date(year, 1, 2 if year == 2024 else 1)
    cutoff = date(year, 12, 31)
    warnings, outcomes = defaultdict(set), defaultdict(set)
    warned, retracted, uncertain = set(), set(), set()
    for p, a in records.items():
        if p != a.pmid:
            raise ValueError("index mismatch")
        when = getattr(a, clock)
        for kind, other in a.links:
            if kind in {"RetractionIn", "ExpressionOfConcernIn"}:
                day = getattr(records.get(other), clock, None)
                if not day:
                    uncertain.add(p)
                elif day <= cutoff:
                    (retracted if kind == "RetractionIn" else warned).add(p)
            elif kind == "ExpressionOfConcernFor" and CONCERN in a.types:
                if not when:
                    uncertain.add(other)
                elif when <= cutoff:
                    warned.add(other)
                    if when >= start:
                        warnings[other].add(p)
            elif kind == "RetractionOf" and a.types & {
                RETRACTION,
                "Retraction of Publication",
            }:
                if not when:
                    uncertain.add(other)
                elif when <= cutoff:
                    retracted.add(other)
                elif when.year == year + 1:
                    outcomes[other].add(p)

    def reason(p):
        if p not in records:
            return "missing"
        day = getattr(records[p], clock)
        if not day or p in uncertain:
            return "unresolved"
        if day > cutoff:
            return "too_late"
        if p in retracted:
            return "prior_retraction"
        return None

    targets = {p for p in warnings if not reason(p)}
    excluded = Counter(reason(p) for p in warnings.keys() - targets)
    pairs = {}
    used = set()
    for p in sorted(targets):
        a = records[p]
        if not a.matchable():
            continue
        for delta in (-1, 1, -2, 2, -3, 3, -4, 4):
            q = p + delta
            if q in used or q in warned or reason(q):
                continue
            b = records[q]
            if b.matchable() and (a.journal, a.year) == (b.journal, b.year):
                pairs[p] = q
                used.add(q)
                break
    return Cohort(
        dict(warnings),
        dict(outcomes),
        targets,
        set(outcomes),
        pairs,
        uncertain,
        excluded,
    )


def paired(records, pairs, events):
    """Count all four cells. Omit each journal in turn without rematching."""
    pos = set(pairs)
    neg = set(pairs.values())
    if len(neg) != len(pos) or pos & neg:
        raise ValueError("reused pair member")
    journals = Counter(records[p].journal for p in pos)
    delta = Counter()
    for p, q in pairs.items():
        if records[p].journal != records[q].journal:
            raise ValueError("different journals")
        delta[records[p].journal] += int(p in events) - int(q in events)
    both = sum(p in events and q in events for p, q in pairs.items())
    a, b = len(pos & events), len(neg & events)
    sensitivity = [
        (a - b - delta[j]) / (len(pos) - n) for j, n in journals.items() if n < len(pos)
    ]
    return {
        "n": len(pos),
        "both": both,
        "flagged_only": a - both,
        "control_only": b - both,
        "neither": len(pos) - a - b + both,
        "journals": len(journals),
        "largest": max(journals.values(), default=0),
        "omit_one_journal_range": [min(sensitivity), max(sensitivity)]
        if sensitivity
        else None,
    }


def frozen(rows):
    """Return original -> notices from forward links only, separately by type."""
    result = {
        "ExpressionOfConcernFor": defaultdict(set),
        "RetractionOf": defaultdict(set),
    }
    for notice, kind, original in rows:
        if kind not in LINKS or min(notice, original) <= 0:
            raise ValueError("unexpected relation")
        if kind in result:
            result[kind][original].add(notice)
    return tuple(dict(v) for v in result.values())


def replay(early, late):
    """Compare historical snapshots without present-day labels or article dates."""
    w, r = early
    post_w, post_r = late
    eligible = set(w) - set(r)
    new = set(post_r) - set(r)
    return {
        "warned": len(eligible),
        "new_retractions": len(new),
        "followed_by_retraction": len(eligible & new),
        "warnings_lost": len(eligible - post_w.keys()),
        "retractions_lost": len(r.keys() - post_r.keys()),
    }

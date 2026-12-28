"""Test how much a reader can recover from each side of a notice.

Never infer a cause, a decision date, or the validity of an article here.
Preserve the two assertions even if their labelled types differ.
"""

import re
from collections import Counter, defaultdict

from .notice_links import doi
from .pubmed_pairs import RETRACTION


def links(work, field, other):
    found = defaultdict(set)
    for edge in work.get(field, []):
        if doi(edge["DOI"]) == other:
            if not edge.get("type"):
                raise ValueError("untyped relation")
            found[edge.get("source", "unspecified")].add(edge["type"])
    return found


def title(work, pattern):
    names = work.get("title", [])
    if not isinstance(names, list):
        raise TypeError("expected a title list")
    return any(re.match(pattern, x.strip(), re.IGNORECASE) for x in names)


def article_alerts(work):
    """Screen an original with no prior knowledge of its notice DOI.

    A positive result identifies a work to check. The source and partner
    must still be read to identify which notice triggered the alert.
    """
    alerts = defaultdict(set)
    for edge in work.get("updated-by", []):
        if edge["type"] == "retraction":
            alerts[edge.get("source", "unspecified")].add(doi(edge["DOI"]))
    return dict(alerts)


def screen_article(key, works):
    """One DOI in, source-labelled partners out. Absence never implies clearance."""
    key = doi(key)
    if key not in works:
        return {"doi": key, "status": "record_missing", "links": {}}
    work = works[key]
    if doi(work["DOI"]) != key:
        raise ValueError("record indexed under another DOI")
    alerts = article_alerts(work)
    return {
        "doi": key,
        "status": "inspect_notice" if alerts else "no_incoming_retraction_link",
        "links": {k: sorted(v) for k, v in alerts.items()},
    }


def classify(row, works, med):
    n, a = doi(row["notice"]), doi(row["target"])
    if n == a:
        raise ValueError("expected distinct records")
    notice, target = works.get(n, {}), works.get(a, {})
    for key, work in [(n, notice), (a, target)]:
        if key in works and doi(work["DOI"]) != key:
            raise ValueError("record indexed under another DOI")

    forward = links(notice, "update-to", a)
    back = links(target, "updated-by", n)
    own = (
        links(target, "update-to", a)["publisher"]
        | links(target, "updated-by", a)["publisher"]
    )
    publisher = forward["publisher"]
    registry = forward["retraction-watch"]
    alert = "retraction" in publisher
    erratum = "erratum" in publisher
    rev = "retraction" in back["publisher"]
    self_link = "retraction" in own
    marked = title(target, r"retracted\s*:")
    withdrawn = title(target, r"withdrawn\s*:")
    wording = title(notice, r"retraction\b")
    registry_alert = "retraction" in registry
    article_signal = alert or rev or self_link or marked
    additional = row.get("also_retracted", False)
    alerts = screen_article(a, works)["links"]
    original_pub = set(alerts.get("publisher", []))
    original_both = original_pub | set(alerts.get("retraction-watch", []))
    # MED requires a verified notice DOI and publication type. Pair-specific
    # corroboration also needs the target DOI and the directed NLM link.
    notices = [med[int(k)] for k in row["notice_pmids"] if int(k) in med]
    originals = [med[int(k)] for k in row["target_pmids"] if int(k) in med]
    verified = [r for r in notices if r.doi == n and RETRACTION in r.types]
    paired = any(
        ("RetractionOf", x.pmid) in r.links
        for r in verified
        for x in originals
        if x.doi == a
    )
    return {
        "missing_notice": n not in works,
        "missing_target": a not in works,
        "publisher_forward": alert,
        "publisher_erratum": erratum,
        "publisher_reverse": rev,
        "registry_forward": registry_alert,
        "combined_forward": alert or registry_alert,
        "combined_article": article_signal or registry_alert,
        "original_only_publisher": bool(original_pub),
        "original_only_either": bool(original_both),
        "original_only_exact_or_self": bool(original_both & {n, a}),
        "split_type": erratum and "retraction" in registry,
        "same_target_title_conflict": wording and erratum,
        "publisher_either": alert or rev,
        "self_link": self_link,
        "with_self": alert or rev or self_link,
        "title_retracted": marked,
        "title_withdrawn": withdrawn,
        "with_title": article_signal,
        "correction_retracted_target": additional,
        "correction_retracted_flagged": additional and article_signal,
        "notice_retraction_title": wording,
        "notice_type_or_title_lead": alert or (erratum and wording),
        "med_notice_id": bool(row["notice_pmids"]),
        "med_target_id": bool(row["target_pmids"]),
        "med_verified": bool(verified),
        "med_pair": paired,
        "med_pair_erratum": paired and erratum,
        "med_pair_split": paired and erratum and "retraction" in registry,
        "med_pair_publisher": paired and alert,
        "med_pair_original_publisher": paired and bool(original_pub),
        "med_pair_original_either": paired and bool(original_both),
        "med_pair_combined_forward": paired and (alert or registry_alert),
        "med_pair_combined_article": paired and (article_signal or registry_alert),
        "med_pair_unmarked": paired and not article_signal,
        "med_pair_unmarked_removed": paired
        and not article_signal
        and title(target, r"removed\s*:"),
    }


def sets(row):
    kind = row["kind"]
    group = "1016" if row["notice"].startswith("10.1016/") else "other"
    panels = ["all", group]
    if group == "1016" and not re.match(
        r"10\.1016/j\.(?:frl|irfa|iref|ribaf|compbiomed)\.", row["target"]
    ):
        panels.append("1016_holdout")
    for panel in panels:
        yield f"{kind}_{panel}"
        if row["health"]:
            yield f"{kind}_{panel}_health"


def evaluate(rows, works, med):
    metrics = defaultdict(Counter)
    targets = defaultdict(set)
    notices = defaultdict(set)
    pair_ids = set()
    labels = {}
    for r in rows:
        key = (r["kind"], doi(r["notice"]), doi(r["target"]))
        if key in pair_ids:
            raise ValueError("duplicate labelled pair")
        pair_ids.add(key)
        flags = classify(r, works, med if r["health"] else {})
        labels[key] = flags
        for group in sets(r):
            metrics[group].update(flags)
            metrics[group]["pairs"] += 1
            targets[group].add(key[2])
            notices[group].add(key[1])
    return {
        k: {**v, "targets": len(targets[k]), "notices": len(notices[k])}
        for k, v in sorted(metrics.items())
    }, labels

"""Which JATS table rows point to a previously retracted source?

pm contains original PMIDs. known contains original DOIs. rev maps
DOIs to all linked PMIDs. Conflicts stay in the output for inspection.
A citation may discuss or explicitly exclude the source.
"""

import re
from datetime import date

from .notice_links import doi


def norm(s):
    try:
        return doi(s)
    except ValueError:
        return None


def text(x):
    return " ".join("".join(x.itertext()).split())


def identify(ref, pm, known, rev):
    ids = set()
    ds = set()
    for tag in ref.iter("pub-id"):
        part = text(tag)
        kind = tag.get("pub-id-type")
        if kind == "pmid" and part.isdigit():
            ids.add(int(part))
        elif kind == "doi" and (d := norm(part)):
            ds.add(d)
    mapped = {p for d in ds for p in rev.get(d, ())}
    if not (ids & pm or ds & known or mapped & pm):
        return None
    if len(ids) > 1 or len(ds) > 1:
        return "conflict"
    if ds:
        d = next(iter(ds))
        linked = rev.get(d, set())
        if len(linked) > 1 or (ids and linked and ids != linked):
            return "conflict"
        if ids and not linked and d not in known and ids & pm:
            return "pmid_only_unverified_doi"
        ids.update(linked)
    from_p = bool(ids & pm)
    from_d = bool(ds & known)
    return "both" if from_p and from_d else "registry" if from_d else "archive"


def timeline(root):
    meta = root.find("./front/article-meta")
    if meta is None:
        return {}
    dates = {}
    for item in [*meta.findall("pub-date"), *meta.findall("history/date")]:
        try:
            when = date(*(int(item.findtext(f)) for f in ("year", "month", "day")))
        except (TypeError, ValueError):
            continue
        kind = item.get("date-type") or item.get("pub-type") or "undated"
        dates[kind] = min(dates.get(kind, "9999-12-31"), when.isoformat())
    return dates


def scan(root, pm, known, rev):
    hits = {}
    for ref in root.iter("ref"):
        link = identify(ref, pm, known, rev)
        if not link or not ref.get("id"):
            continue
        rid = ref.get("id")
        if rid in hits:
            raise ValueError("duplicate reference")
        hits[rid] = {
            "source": link,
            "tables": [],
            "rows": [],
            "marked": bool(re.search("retract|withdrawn", text(ref), re.IGNORECASE)),
        }
    if not hits:
        return {}
    for i, table in enumerate(root.iter("table-wrap"), 1):
        label = table.get("id") or str(i)

        def cited(node):
            return {
                key
                for x in node.iter("xref")
                for key in x.get("rid", "").split()
                if key in hits
            }

        for r in cited(table):
            hits[r]["tables"].append(label)
        for n, row in enumerate(table.iter("tr"), 1):
            for r in cited(row):
                hits[r]["rows"].append([label, n])
    return hits

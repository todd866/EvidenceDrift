"""Compare observations of Crossref retraction links on a common panel.

Supply two complete captures with title, update-to and updated-by fields
requested. Capture order comes from the caller. Relation and issue dates
do not say when a flag appeared. A change in what a record displays does
not establish an editorial decision.
"""

from collections import Counter, defaultdict

from .notice_links import doi, inventory


def _capture(rows):
    index = {}
    for row in rows:
        key = doi(row.get("DOI"))
        if key in index:
            raise ValueError(f"duplicate work within capture: {key}")
        index[key] = row
    found = inventory(index.values())  # validate even unmatched observations
    titled = {k for k, r in index.items() if any(t.strip() for t in r.get("title", []))}
    return index, titled, set(found["targets"])


def _flags(index, shared, panel):
    # A notice's absence from one search cannot erase an outgoing link.
    # Restrict the *reporting* records to DOIs returned in both searches.
    found = inventory(index[k] for k in shared)
    linked = panel.intersection(found["targets"])
    flags = {
        "title": (
            linked.difference(found["without_retracted_title"])
            | panel.intersection(found["title_only"])
        ),
        "incoming": linked.difference(found["outgoing_only"]),
        "outgoing": linked.difference(found["incoming_only"]),
        "linked": linked,
    }
    sources = defaultdict(set)
    for k in shared:
        for field in ("updated-by", "update-to"):
            for rel in index[k].get(field, []):
                if rel["type"] != "retraction":
                    continue
                target = k if field == "updated-by" else doi(rel["DOI"])
                if target in panel:
                    source = rel.get("source") or "unspecified"
                    if not isinstance(source, str):
                        raise ValueError("invalid relation source")
                    sources[source].add(target)
    return flags, sources


def _state(flags, key):
    return (
        "+".join(f for f in ("title", "incoming", "outgoing") if key in flags[f])
        or "none"
    )


def compare(before, after):
    """Compare titled targets with a record in both captures.

    Incoming is reported by the target. Outgoing comes from a notice,
    possibly the same work. Counts of outside targets refer to retraction
    targets without a corresponding *primary record* in that capture.
    Unmatched notices count otherwise eligible targets whose sole source
    of a link is a notice record missing from the other capture.
    """
    a, titled_a, targets_a = _capture(before)
    b, titled_b, targets_b = _capture(after)
    shared = a.keys() & b.keys()
    panel = titled_a & titled_b
    old, src_a = _flags(a, shared, panel)
    new, src_b = _flags(b, shared, panel)
    matrix = defaultdict(Counter)
    changed = {}
    for key in sorted(panel):
        x, y = _state(old, key), _state(new, key)
        matrix[x][y] += 1
        if x != y:
            changed[key] = [x, y]
    return {
        "shared": len(shared),
        "compared": len(panel),
        "only_before": len(a) - len(shared),
        "only_after": len(b) - len(shared),
        "missing_title": len(shared - panel),
        "outside_targets": {
            "before": len(targets_a - a.keys()),
            "after": len(targets_b - b.keys()),
        },
        "unmatched_notice_targets": {
            "before": len((targets_a & panel) - old["linked"]),
            "after": len((targets_b & panel) - new["linked"]),
        },
        "matrix": {k: dict(v) for k, v in matrix.items()},
        "changed": changed,
        "totals": {
            "before": {k: len(old[k]) for k in old},
            "after": {k: len(new[k]) for k in old},
            "union": {k: len(old[k] | new[k]) for k in old},
        },
        "gained": {k: sorted(new[k] - old[k]) for k in old},
        "lost": {k: sorted(old[k] - new[k]) for k in old},
        "by_source": {
            k: {
                "before": len(src_a[k]),
                "after": len(src_b[k]),
                "gained": sorted(src_b[k] - src_a[k]),
                "lost": sorted(src_a[k] - src_b[k]),
            }
            for k in sorted(src_a.keys() | src_b.keys())
        },
    }

"""Compare a grouped bibliography with a flat export, checking identifiers at both ends."""

import json
import re
import sys
import unicodedata
from collections import Counter, defaultdict
from hashlib import sha256
from pathlib import Path

from defusedxml import ElementTree as ET

from .citation_paths import labels, text

EDITIONS = {
    "flat": (
        "https://pmc-oa-opendata.s3.amazonaws.com/PMC6388086.1/PMC6388086.1.xml",
        "4d2c87ce20802d9ce9f35283487c1052d8e50f61aa8279008314252071d0a5e4",
    ),
    "grouped": (
        "https://pmc-oa-opendata.s3.amazonaws.com/PMC6388086.2/PMC6388086.2.xml",
        "0e0f48c43e92578327f73fe6a281a0758896d08e88c21c8dc055907c95ad12fd",
    ),
}
HREF = "{http://www.w3.org/1999/xlink}href"


def norm(s):
    return "".join(c for c in unicodedata.normalize("NFKD", s).lower() if c.isalnum())


def ids(r):
    codes = defaultdict(set)
    for x in r.findall(".//ext-link") + r.findall(".//pub-id"):
        kind = x.get("pub-id-type") or x.get("ext-link-type")
        val = x.get(HREF) or text(x)
        if kind in ("pmid", "doi") and val:
            codes[kind].add(val.lower().strip())
    return codes


def relation(a, bs):
    """Disjoint only when a shared identifier type covers the whole group."""
    status = set()
    for kind in ("pmid", "doi"):
        if len(a[kind]) != 1 or not bs or any(len(b[kind]) != 1 for b in bs):
            continue
        status.add("within" if any(a[kind] & b[kind] for b in bs) else "outside")
    if len(status) > 1:
        return "conflict"
    return next(iter(status), "unresolved")


ROLES = {
    "included": (
        "Characteristics of included studies",
        "References to studies included in this review",
    ),
    "excluded": (
        "Characteristics of excluded studies",
        "References to studies excluded from this review",
    ),
    "awaiting": (
        "Characteristics of studies awaiting assessment",
        "References to studies awaiting assessment",
    ),
    "ongoing": ("Characteristics of ongoing studies", "References to ongoing studies"),
}


def study_labels(root):
    """Only study headings and the first column of the exclusions table."""
    mapping = {}
    for sec in root.findall(".//sec"):
        for role, (prefix, _) in ROLES.items():
            if not (sec.findtext("title") or "").startswith(prefix):
                continue
            query = ".//tr/td[1]//xref" if role == "excluded" else ".//caption//xref"
            for x in sec.findall(query):
                if x.get("ref-type") not in {"bibr", "ref-list", "sec"}:
                    continue
                key = norm(text(x))
                if not key or key in mapping:
                    raise ValueError("duplicate or missing study label")
                mapping[key] = (role, x.get("rid"))
    return mapping


def transition_audit(flat, grouped):
    """Compare flat destinations against the complete category index of the other copy.

    Mapping by exact unique PMID does not require any assumption about reference order.
    A label-to-identifier mismatch can happen even when the status stays the same.
    """
    old = study_labels(flat)
    new = study_labels(grouped)
    if not old or old.keys() != new.keys():
        raise ValueError("study label sets differ")
    refs = labels(flat)
    membership = defaultdict(set)
    targets = {}
    names = {title: role for role, (_, title) in ROLES.items()}
    for parent in grouped.findall(".//ref-list"):
        role = names.get(parent.findtext("title"), "other")
        for group in parent.findall("./ref-list"):
            if group.find("./ref-list") is not None:
                continue
            anchor = group.get("id")
            heading = norm(group.findtext("title", "").split("{")[0])
            if not heading or not anchor or anchor in targets:
                raise ValueError("ambiguous study group")
            reports = group.findall(".//ref")
            targets[anchor] = (role, heading)
            for r in reports:
                for pmid in ids(r)["pmid"]:
                    membership[pmid].add(role)
    result = defaultdict(Counter)
    groups = defaultdict(set)
    details = []
    for label, (role, rid) in old.items():
        new_role, group = new[label]
        if group not in targets or rid not in refs:
            raise ValueError("unresolved study reference")
        list_role, heading = targets[group]
        if new_role != role or role != list_role or heading != label:
            raise ValueError("study label or status changed")
        codes = ids(refs[rid])
        dest = "unresolved"
        if len(codes["pmid"]) == 1:
            mid = next(iter(codes["pmid"]))
            if len(membership[mid]) == 1:
                dest = next(iter(membership[mid]))
                groups[role, dest].add(mid)
                if dest != role:
                    details.append(
                        {
                            "flat_anchor": rid,
                            "group": group,
                            "PMID": mid,
                            "from": role,
                            "to": dest,
                        }
                    )
        result[role][dest] += 1
    return {
        "by_label": dict(result),
        "distinct_pmids": {a + "->" + b: len(mids) for (a, b), mids in groups.items()},
        "crossings": details,
    }


def compare(flat, grouped):
    refs = labels(flat)
    other = labels(grouped)
    sections = {
        e.get("id"): e
        for e in grouped.iter()
        if e.tag in ("sec", "ref-list")
        if re.fullmatch("CD011689-bbs2-[0-9]+", e.get("id", ""))
    }
    lookup = defaultdict(set)
    for x in grouped.findall(".//xref"):
        if x.get("rid") in sections:
            lookup[norm(text(x))].add(x.get("rid"))
    parents = {child: parent for parent in grouped.iter() for child in parent}
    study = {}
    for node in grouped.findall(".//xref"):
        section = node.get("rid")
        if section not in sections:
            continue
        cur = node
        while cur in parents:
            cur = parents[cur]
            if cur.tag == "sec" and (cur.findtext("title") or "").startswith(
                "Characteristics of "
            ):
                title = cur.findtext("title")
                if title.startswith(
                    "Characteristics of included studies"
                ) and node in list(cur.findall(".//caption//xref")):
                    study[section] = "included"
                elif title.startswith("Characteristics of excluded studies"):
                    study[section] = "excluded"
                elif title.startswith("Characteristics of studies awaiting"):
                    study[section] = "awaiting"
                elif title.startswith("Characteristics of ongoing studies"):
                    study[section] = "ongoing"
                break
    classes = defaultdict(Counter)
    counts = Counter()
    examples = {}
    links = defaultdict(set)
    for x in flat.findall(".//xref[@ref-type='bibr']"):
        links[x.get("rid")].add(norm(text(x)))
    for rid, names in links.items():
        if rid not in refs or len(names) != 1 or len(lookup[next(iter(names))]) != 1:
            counts["not_paired"] += 1
            continue
        name = next(iter(names))
        section = next(iter(lookup[name]))
        sec = sections[section]
        if norm(sec.findtext("title").split("{")[0]) != name:
            counts["heading_differs"] += 1
            continue
        rr = sec.findall(".//ref")
        a = ids(refs[rid])
        bs = [ids(r) for r in rr]
        state = relation(a, bs)
        if section in study:
            c = classes[study[section]]
            c["paired"] += 1
            positions = {int(e.get("id").split("-")[-1]) for e in rr}
            c["outside_group_position"] += int(rid[1:]) not in positions
            c["single_different_pmid"] += (
                len(bs) == 1
                and len(a["pmid"]) == len(bs[0]["pmid"]) == 1
                and a["pmid"] != bs[0]["pmid"]
            )
            c["outside_id"] += state == "outside"
        counts[state] += 1
        if rid.startswith("b") and int(rid[1:]) == int(section.split("-")[-1]):
            counts["same_number"] += 1
        if len(bs) == 1 and state == "outside":
            counts["single_outside"] += 1
        if rid in {"b61", "b118", "b168", "b226", "b90", "b159"}:
            examples[rid] = {
                "section": section,
                "flat_pmid": sorted(a["pmid"]),
                "group_pmids": [sorted(x["pmid"]) for x in bs],
                "relation": state,
            }
    # Check the underlying list separately, without using any in-text labels.
    order = Counter()
    for rid, r in refs.items():
        peer = other.get(f"CD011689-bib-{int(rid[1:]):04d}")
        order[relation(ids(r), [ids(peer)]) if peer is not None else "missing"] += 1
    return {
        "classes": dict(classes),
        "flat_reports": len(refs),
        "grouped_reports": len(other),
        "flat_anchors": len(links),
        "groups": len(sections),
        "counts": dict(counts),
        "same_position": dict(order),
        "examples": examples,
    }


def report(a, b):
    trees = []
    for path, (_, expected) in zip([a, b], EDITIONS.values(), strict=True):
        raw = Path(path).read_bytes()
        if sha256(raw).hexdigest() != expected:
            raise ValueError("edition changed")
        trees.append(ET.fromstring(raw))
    return {**compare(*trees), "status": transition_audit(*trees)}


if __name__ == "__main__":
    print(json.dumps(report(*sys.argv[1:]), indent=2))

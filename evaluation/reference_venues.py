"""Audit version identity in the ESMO abstract example.

The vocabulary below covers the venues read in these references only. A
venue cue is a prompt for inspection. Do not silently change linked DOIs.
"""

import json
import re
import sys
from collections import Counter
from hashlib import sha256
from pathlib import Path

from .notice_links import doi

PREFIX = "10.1016/j.annonc.2025.08."
FRAME_SHA256 = "8d7559de2b3eb79becee2d44d73d0a788eb7614365b713e7faadf5f29d6a5419"
# Source DOI and deposited key, grouped by target. No copied bibliographies.
FRAME = """3607 10.3389/fimmu.2026.1904196 B17
3607 10.1186/s12967-025-07483-2 7483_CR49
3607 10.3389/fimmu.2026.2011824 B95
2516 10.3390/curroncol33070391 ref_11
460 10.3389/fimmu.2025.1697008 B128
457 10.1109/esci68015.2026.11493216 ref12
457 10.1111/aos.70136 e_1_2_11_9_1
457 10.1109/icoei68323.2026.11542188 ref12
457 10.53941/tai.2026.100018 ref17
3406 10.3389/fonc.2026.1804379 B123
3406 10.3389/fimmu.2026.1900179 B110
2949 10.1186/s12982-026-01492-2 1492_CR23"""


def cues(ref):
    journal = ref.get("journal-title", "")
    free = ref.get("unstructured", "")
    found = set()
    for name, pattern in [
        ("arxiv", r"\barxiv\b"),
        ("advanced_science", r"\badv(?:anced)?\.?\s+sci(?:ence)?\b"),
        ("current_oncology", r"\bcurr(?:ent)?\.?\s+oncol(?:ogy)?\b"),
        ("advanced_research", r"\bj\.?\s+adv\.?\s+res\b"),
        ("annals_of_oncology", r"\bann\.?\s+oncol\b|\bannals of oncology\b"),
    ]:
        if re.search(pattern, journal + " " + free, re.IGNORECASE):
            found.add(name)
    return found


def classify(ref):
    labels = cues(ref)
    same = "annals_of_oncology" in labels
    if labels and not same:
        return "other_venue"
    if (
        len(labels) == 1
        and same
        and str(ref.get("volume")) == "36"
        and re.fullmatch("S[0-9]+", ref.get("first-page", ""))
        and re.match(r"^\d+(?:eP|P|MO|CN|TiP|eTiP)\b", ref.get("article-title", ""))
    ):
        return "abstract_corroborated"
    return "unresolved"


def census(abstracts, citing):
    """Fail closed when references, identifiers or counts have changed."""
    expected = {
        (doi(source), key): PREFIX + suffix
        for suffix, source, key in (line.split() for line in FRAME.splitlines())
    }
    counts = {}
    titles = {}
    for record in abstracts:
        target = doi(record["DOI"])
        if target in counts or not target.startswith(PREFIX):
            raise ValueError("unrecognised or repeated abstract")
        if not any(
            r.get("source") == "publisher"
            and r.get("type") == "retraction"
            and doi(r["DOI"]) == target
            for r in record["update-to"]
        ):
            raise ValueError("missing publisher self-link")
        names = record["title"]
        if (
            not isinstance(names, list)
            or len(names) != 1
            or not names[0].startswith("WITHDRAWN:")
        ):
            raise ValueError("abstract title status changed")
        titles[target] = names[0].split(":", 1)[1].strip()
        counts[target] = record["is-referenced-by-count"]
    if len(counts) != 374 or {a: n for a, n in counts.items() if n} != dict(
        Counter(expected.values())
    ):
        raise ValueError("target or citation coverage changed")
    found = {}
    sources = set()
    for record in citing:
        source = doi(record["DOI"])
        if source in sources:
            raise ValueError("duplicate citing record")
        sources.add(source)
        for ref in record["reference"]:
            if not ref.get("DOI"):
                continue
            try:
                target = doi(ref["DOI"])
            except ValueError:
                if PREFIX in ref["DOI"].lower():
                    raise
                continue
            if target not in counts:
                continue
            k = (source, ref["key"])
            if k in found or expected.get(k) != target:
                raise ValueError("reference collision or changed attribution")
            label = classify(ref)
            if label == "abstract_corroborated" and (
                not titles[target]
                or titles[target].split()[0] != ref["article-title"].split()[0]
            ):
                label = "unresolved"
            found[k] = (
                target,
                ref.get("doi-asserted-by", "unspecified"),
                label,
            )
    if set(found) != set(expected):
        raise ValueError("missing keyed reference")
    if len({(k[0], v[0]) for k, v in found.items()}) != len(found):
        raise ValueError("repeated work pair")
    return found


def replay(abstract_path, citation_path):
    def items(path):
        payload = json.loads(Path(path).read_bytes())
        msg = payload["message"]
        if payload["status"] != "ok" or len(msg["items"]) != msg["total-results"]:
            raise ValueError("incomplete Crossref response")
        return msg["items"]

    records = items(abstract_path)
    keys = "\n".join(sorted(doi(x["DOI"]) for x in records))
    if sha256(keys.encode()).hexdigest() != FRAME_SHA256:
        raise ValueError("abstract identifiers changed")
    return Counter(
        (source, label)
        for _, source, label in census(records, items(citation_path)).values()
    )


if __name__ == "__main__":
    for (source, label), n in sorted(replay(*sys.argv[1:]).items()):
        print(source, label, n)

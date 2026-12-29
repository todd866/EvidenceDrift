"""Measure JATS reference coverage, never infer a treatment effect from a link."""

import gzip
import json
import re
import sys
from collections import Counter, defaultdict
from hashlib import sha256
from pathlib import Path

from .citation_fetch import group, validate

YEAR = re.compile(r"(?<!\d)(?:19|20)\d{2}(?!\d)")


def text(node):
    return " ".join("".join(node.itertext()).split())


def labels(root):
    out = {}
    for r in root.findall(".//ref"):
        key = r.get("id")
        if key:
            if key in out:
                raise ValueError("ambiguous reference anchors")
            out[key] = r
    return out


def signals(root, refs):
    """Count explicit article-year disagreements. One work can appear many times."""
    seen = set()
    for x in root.findall(".//xref[@ref-type='bibr']"):
        rid = x.get("rid", "")
        if rid not in refs:
            continue
        years = YEAR.findall(text(x))
        target = refs[rid].findall(".//year")
        if len(years) != 1 or len(target) != 1 or not YEAR.fullmatch(text(target[0])):
            continue
        seen.add((rid, years[0], text(target[0])))
    return sorted(seen)


def excerpt_at(block, anchor, limit=1200):
    """Keep the actual reference visible even at the end of a long paragraph."""
    if limit < 32:
        raise ValueError("excerpt too short")
    chunks = []

    def walk(node):
        if node is anchor:
            chunks.append(None)
            chunks.append(text(node))
            return
        chunks.append(node.text or "")
        for child in node:
            walk(child)
            chunks.append(child.tail or "")

    walk(block)
    i = chunks.index(None)
    before = " ".join("".join(chunks[:i]).split())
    after = " ".join("".join(chunks[i + 2 :]).split())
    marker = "⟦" + chunks[i + 1][: limit // 2] + "⟧"
    window = limit - len(marker) - 2
    left = min(len(before), max(window // 2, window - len(after)))
    return " ".join(
        [before[len(before) - left :], marker, after[: window - left]]
    ).strip()


def paths(root, refs):
    parents = {c: p for p in root.iter() for c in p}
    locations = defaultdict(list)

    def locate(node, rid, how):
        anchor = node
        context = node
        section = ""
        while node in parents:
            node = parents[node]
            if node.tag in ("tr", "caption", "p") and context.tag not in (
                "tr",
                "caption",
            ):
                context = node
            if node.tag in ("sec", "body", "back"):
                section = node.findtext("title") or node.tag
                break
        locations[rid].append(
            {
                "kind": how,
                "section": section,
                "block": context.tag,
                "excerpt": excerpt_at(context, anchor),
            }
        )

    # Expand only consecutive sibling endpoints whose whole numbered reference
    # list segment exists uniquely. Do not bridge another citation or prose.
    nums = defaultdict(list)

    def number(node):
        if node is None:
            return None
        m = re.fullmatch(r"\[?([1-9]\d{0,4})[.\]]?", text(node))
        return int(m[1]) if m else None

    for rid, r in refs.items():
        n = number(r.find("label"))
        if n:
            nums[n].append(rid)
    for p in root.iter():
        last = None
        for x in p:
            if x.tag != "xref" or x.get("ref-type") not in {"bibr", "ref"}:
                last = None
                continue
            keys = x.get("rid", "").split()
            for rid in keys:
                if rid in refs:
                    locate(x, rid, "direct")
            if last is not None and (last.tail or "").strip() in ("-", "–", "—", "−"):
                lo, hi = number(last), number(x)
                if (
                    lo
                    and hi
                    and lo + 1 < hi <= lo + len(refs)
                    and nums.get(lo) == last.get("rid", "").split()
                    and nums.get(hi) == keys
                    and all(len(nums.get(i, [])) == 1 for i in range(lo, hi + 1))
                ):
                    for i in range(lo + 1, hi):
                        locate(x, nums[i][0], "range")
            last = x
    return locations


def identify(refs, seed, doi):
    matches = []
    for rid, r in refs.items():
        ids = defaultdict(set)
        for val in r.findall(".//pub-id"):
            ids[val.get("pub-id-type")].add(text(val).lower())
        wanted = {"pmid": str(seed), "doi": doi.lower()}
        if any(v in ids[k] for k, v in wanted.items()):
            conflict = any(ids[k] and ids[k] != {v} for k, v in wanted.items())
            matches.append((rid, conflict))
    if not matches:
        return "no_id", None
    if len(matches) > 1 or matches[0][1]:
        return "ambiguous", None
    return "identified", matches[0][0]


def run(folder, pairs=None):
    raw = (folder / "screen.json").read_bytes()
    screen = json.loads(raw)["reviews"]
    meta = json.loads((folder / "coverage.json").read_text())
    if meta["screen"] != sha256(raw).hexdigest() or set(meta["records"]) != set(screen):
        raise ValueError("partial or wrong coverage")
    if pairs is None:
        pairs = {}
        for line in (folder.parent / "notice-evidence.jsonl").read_text().splitlines():
            r = json.loads(line)
            if r["med_pair"] and r["kind"] == "Retraction":
                (seed,) = r["target_pmids"]
                if int(seed) in pairs:
                    raise ValueError("duplicate seed")
                pairs[int(seed)] = r["target"]
    counts = Counter()
    rows = {}
    for k, v in screen.items():
        item = meta["records"][k]
        state = item["status"]
        counts[state] += 1
        rows[k] = {"group": group(v), "state": state, "links": {}}
        if state == "matched":
            blob = gzip.decompress((folder / "open" / f"{int(k)}.xml.gz").read_bytes())
            if sha256(blob).hexdigest() != item["sha256"]:
                raise ValueError("edition changed")
            root = validate(blob, k, v)
            refs = labels(root)
            places = paths(root, refs)
            years = signals(root, refs)
            rows[k].update(
                year_pairs=len(years), year_mismatch=sum(a != b for _, a, b in years)
            )
        for a in v["seeds"]:
            row = {"source": pairs[a], "status": state, "anchor": None, "contexts": []}
            if state == "matched":
                tag, rid = identify(refs, a, pairs[a])
                row.update(anchor=rid, status=tag, contexts=places.get(rid, []))
                if rid:
                    counts["with_context" if row["contexts"] else "no_context"] += 1
                    counts["range_only"] += bool(row["contexts"]) and all(
                        c["kind"] == "range" for c in row["contexts"]
                    )
            counts["link_" + row["status"]] += 1
            rows[k]["links"][a] = row
    return {"counts": dict(counts), "documents": rows}


if __name__ == "__main__":
    folder = Path(sys.argv[1])
    data = run(folder)
    (folder / "paths.json").write_text(json.dumps(data, sort_keys=True))
    print(data["counts"])

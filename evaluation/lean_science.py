"""LeanScience citation compiler. The binary is an index, not a verdict."""

import gzip
import json
import re
import sys
from hashlib import sha256
from pathlib import Path

from .citation_fetch import validate
from .citation_paths import identify, labels, paths
from .duped_forward import catalogue, reverse

MAGIC = b"LSC1"
MAX = (1 << 32) - 1
REFERENCE, XML, TABLE, CAPTION, NOTICE, EXTRA = 1, 2, 4, 8, 16, 32


def positive(x):
    return type(x) is int and 0 < x <= MAX


def legal(m):
    return (
        type(m) is int
        and 0 <= m < 64
        and (not m & (TABLE | CAPTION | NOTICE) or m & XML)
        and (not m & EXTRA or (m & NOTICE and not m & REFERENCE))
    )


def encode(edges, flags):
    """Sorted source, degree and delta-coded citing IDs. Unsigned LEB128."""
    data = bytearray(MAGIC)

    def put(n):
        while n >= 128:
            data.append(128 | (n & 127))
            n >>= 7
        data.append(n)

    if not all(map(positive, edges)):
        raise ValueError("invalid source")
    put(len(edges))
    seen = 0
    for s in sorted(edges):
        put(s)
        targets = edges[s]
        if not all(map(positive, targets)):
            raise ValueError("invalid target")
        put(len(targets))
        last = 0
        for t in sorted(targets):
            key = (s, t)
            m = flags.get(key, 0)
            if not legal(m) or s == t or t <= last:
                raise ValueError("invalid edge")
            seen += key in flags
            put(((t - last) << 6) | m)
            last = t
    if len(flags) != seen:
        raise ValueError("evidence without edge")
    return bytes(data)


def decode(data):
    if not data.startswith(MAGIC):
        raise ValueError("format")
    pos = len(MAGIC)

    def get():
        nonlocal pos
        n = 0
        for shift in range(0, 42, 7):
            if pos >= len(data):
                raise ValueError("truncated")
            b = data[pos]
            pos += 1
            n |= (b & 127) << shift
            if b < 128:
                if shift and not b:
                    raise ValueError("noncanonical")
                return n
        raise ValueError("oversize")

    edges, flags = {}, {}
    previous = 0
    for _ in range(get()):
        s = get()
        if not previous < s <= MAX:
            raise ValueError("source order")
        previous = s
        edges[s] = []
        last = 0
        for _ in range(get()):
            delta, m = divmod(get(), 64)
            last += delta
            if not delta or last > MAX or s == last or not legal(m):
                raise ValueError("invalid edge")
            edges[s].append(last)
            if m:
                flags[s, last] = m
    if pos != len(data):
        raise ValueError("trailing bytes")
    return edges, flags


def compile_graph(snapshot, folder):
    content = snapshot.read_bytes()
    report = json.loads((folder / "forward.json").read_bytes())
    if sha256(content).hexdigest() != report["snapshot"]:
        raise ValueError("catalogue changed")
    papers, _ = catalogue(content)
    edges = {
        int(k): v for k, v in json.loads((folder / "graph.json").read_bytes()).items()
    }
    inv = reverse(papers, edges)
    canonical = json.dumps(edges, sort_keys=True, separators=(",", ":")).encode()
    if report["citations"] != sum(map(len, edges.values())) or report["citing"] != len(
        inv
    ):
        raise ValueError("graph changed")
    if report.get("links_sha256") != sha256(canonical).hexdigest():
        raise ValueError("link snapshot mismatch")
    flags = {}
    receipts = {}
    misses = []
    for key, r in report["candidates"].items():
        k = int(key)
        if set(r["seeds"]) != inv[k] or not set(r["confirmed"]) <= inv[k]:
            raise ValueError("bad candidate")
        acq = r["acquisition"]
        for s in r["confirmed"]:
            flags[s, k] = REFERENCE
        if acq["status"] != "matched":
            continue
        raw = gzip.decompress((folder / "jats" / f"{k}.xml.gz").read_bytes())
        if sha256(raw).hexdigest() != acq["sha256"]:
            raise ValueError("article changed")
        a = validate(raw, k, r)
        refs = labels(a)
        loc = paths(a, refs)
        selected = {}
        for s in r["seeds"]:
            state, rid = identify(refs, s, papers[s]["doi"])
            if state == "identified":
                selected[s] = rid
            else:
                misses.append([s, k, state])
        notices = {}
        for rid, node in refs.items():
            for z in node.findall(
                './/related-article[@related-article-type="retraction-forward"]'
            ):
                notice = z.get("{http://www.w3.org/1999/xlink}href", "")
                ids = {i.text for i in node.findall('.//pub-id[@pub-id-type="pmid"]')}
                if (
                    len(ids) != 1
                    or not re.fullmatch(r"[1-9][0-9]{0,9}", next(iter(ids)) or "")
                    or int(next(iter(ids))) > MAX
                    or not re.fullmatch(r"PMC[1-9][0-9]*", notice)
                ):
                    misses.append([rid, k, "unresolved notice"])
                    continue
                s = int(next(iter(ids)))
                if identify(
                    refs,
                    s,
                    papers.get(s, {}).get("doi")
                    or next(
                        (
                            i.text
                            for i in node.findall('.//pub-id[@pub-id-type="doi"]')
                            if i.text
                        ),
                        "",
                    ),
                ) != ("identified", rid):
                    misses.append([s, k, "ambiguous notice"])
                    continue
                selected[s] = rid
                notices.setdefault(s, []).append(notice)
        for s, rid in selected.items():
            m = flags.get((s, k), 0) | XML
            hits = loc.get(rid, [])
            if any(h["block"] == "tr" for h in hits):
                m |= TABLE
            if any(h["block"] == "caption" for h in hits):
                m |= CAPTION
            if s in notices:
                m |= NOTICE
            if s not in inv[k]:
                edges.setdefault(s, []).append(k)
                m |= EXTRA
            flags[s, k] = m
            receipts[f"{s}/{k}"] = [
                rid,
                notices.get(s, []),
                [
                    [h["kind"], h["block"], sha256(h["excerpt"].encode()).hexdigest()]
                    for h in hits
                ],
            ]
    blob = encode(edges, flags)
    if decode(blob) != ({s: sorted(v) for s, v in edges.items()}, flags):
        raise ValueError("round trip")
    evidence = {
        "snapshot": report["snapshot"],
        "links_sha256": report["links_sha256"],
        "graph": sha256(blob).hexdigest(),
        "documents": {
            k: [r["pmc"], r["acquisition"].get("sha256"), r["confirmed"]]
            for k, r in report["candidates"].items()
        },
        "receipts": receipts,
        "unresolved": misses,
    }
    side = gzip.compress(
        json.dumps(evidence, separators=(",", ":"), sort_keys=True).encode(), mtime=0
    )
    (folder / "science.lsc").write_bytes(blob)
    (folder / "receipts.json.gz").write_bytes(side)
    return {
        "bytes": len(blob),
        "receipts_bytes": len(side),
        "elink_json_bytes": len(canonical),
        "sources": len(edges),
        "edges": sum(map(len, edges.values())),
        "bits": [
            sum(bool(m & b) for m in flags.values()) for b in [1, 2, 4, 8, 16, 32]
        ],
        "unresolved": len(misses),
        "graph": evidence["graph"],
    }


if __name__ == "__main__":
    print(json.dumps(compile_graph(*map(Path, sys.argv[1:])), sort_keys=True))

"""Extract explicitly labelled 95% interval claims from JATS, with exact rounding boxes."""

import gzip
import json
import re
import sys
import unicodedata
from hashlib import sha256
from pathlib import Path

from defusedxml import ElementTree as ET

NUM = r"[+-]?(?:\d{1,8}(?:\.\d{1,9})?|\.\d{1,9})"
CI = r"(?:95\s*%\s*C[Il]|C[Il]\s*95\s*%)"
MATCH = re.compile(
    rf"(?<![\w-])(?P<metric>SMD|WMD|MD|OR|RR|HR)\s*(?:=|:)\s*(?P<est>{NUM})\s*[,;(]?\s*{CI}\s*[:=,]?\s*[\[(]?\s*(?P<lo>{NUM})\s*(?:,|;|to|-)\s*(?P<hi>{NUM})(?!\.\d|\d|%|[Ee][+-]?\d)",
    re.IGNORECASE | re.ASCII,
)
P = re.compile(
    r"\s*[\])]?\s*[,;]?\s*[pP]\s*(=|<|>)\s*(0?\.\d{1,9}|[01])(?!(?:\d|[eE×]|\.\d))"
)
TRANSLATE = str.maketrans({k: "-" for k in "–−‐‑‒—"})


def places(x):
    return len(x.partition(".")[2])


def boxes(values):
    # integer units of half the last digit of the most precise value
    d = max(map(places, values))

    def box(x):
        f = 10 ** (d - places(x))
        center = 2 * int(x.replace(".", "")) * f
        return center - f, center + f

    return 2 * 10**d, [box(x) for x in values]


def checks(metric, values, p):
    scale, ((x, y), (l, u), (v, w)) = boxes(values)
    additive = metric in {"MD", "SMD", "WMD"}
    null = 0 if additive else scale
    # Each statement is an exact integer inequality, not an interpretation.
    if w < l:
        return {"reversed": (w, l)}
    if y < l:
        return {"below": (y, l)}
    if w < x:
        return {"above": (w, x)}
    out = {}
    if additive:
        if 2 * y < l + v:
            out["off_center_low"] = (2 * y, l + v)
        if u + w < 2 * x:
            out["off_center_high"] = (u + w, 2 * x)
    if p:
        op, value = p
        den, [(pmin, pmax)] = boxes([value])
        # Strict p cutoffs refer to the threshold exactly.
        if op == "<":
            pmax = (pmin + pmax) // 2
        if op == ">":
            pmin = (pmin + pmax) // 2
        if (
            op != ">"
            and (20 * pmax < den or op == "<" and 20 * pmax == den)
            and u < null < v
        ):
            out["inside_significant"] = (max(u - null, null - v), 0)
        if op != "<" and 20 * pmin > den and (w < null or l > null):
            out["outside_nonsignificant"] = (min(w - null, null - l), 0)
        if additive and op != ">" and pmax * 100000 <= den and v > u:
            # Under symmetric normal 95% intervals, z<=3.92*max|estimate|/min width.
            # A two-sided p<=1e-5 requires z>4.41.
            a, b = 392 * max(abs(x), abs(y)), 441 * (v - u)
            if a < b:
                out["small_p_normal"] = (a, b)
    return out


def scan(raw):
    root = ET.fromstring(raw)
    ids = {
        e.text
        for e in root.findall("./front/article-meta/article-id[@pub-id-type='pmid']")
    }
    if len(ids) != 1 or not re.fullmatch(r"[1-9][0-9]{0,9}", next(iter(ids)) or ""):
        raise ValueError("ambiguous PMID")
    pmid = int(next(iter(ids)))
    digest = sha256(raw).hexdigest()
    found = []
    for section in ("front/article-meta/abstract", "body"):
        for i, para in enumerate(root.findall(f"./{section}//p")):
            # Nested paragraphs (e.g. in figure captions) have their own locator.
            def plain(node):
                return (node.text or "") + "".join(
                    (
                        " "
                        if c.tag
                        in {
                            "p",
                            "table-wrap",
                            "fig",
                            "ref-list",
                            "table",
                            "supplementary-material",
                        }
                        else plain(c)
                    )
                    + (c.tail or "")
                    for c in node
                )

            t = " ".join(
                unicodedata.normalize("NFKC", plain(para)).translate(TRANSLATE).split()
            )
            for m in MATCH.finditer(t):
                after = t[m.end() :]
                p = P.match(after)
                if p and (
                    float(p[2]) > 1
                    or re.match(
                        r"\s*[,;]?\s*(?:χ|chi|I\s*2|heterogen)",
                        after[p.end() :],
                        re.IGNORECASE,
                    )
                ):
                    p = None
                prob = p.groups() if p else None
                vals = m.group("est", "lo", "hi")
                metric = m["metric"].upper()
                found.append(
                    {
                        "pmid": pmid,
                        "digest": digest,
                        "section": section,
                        "paragraph": i,
                        "anchor": para.get("id"),
                        "offset": m.start(),
                        "metric": metric,
                        "values": vals,
                        "p": prob,
                        "flags": checks(metric, vals, prob),
                    }
                )
    return pmid, digest, found


def certificate(row, tag, i):
    """Prove a statement over all rational values via arbitrary positive common scaling in the rounding boxes."""
    scale, ((x, y), (l, u), (v, w)) = boxes(row["values"])
    unit = "0" if row["metric"] in {"SMD", "MD", "WMD"} else f"{scale}*k"
    suffix = ""
    claims = {
        "reversed": "hi < lo",
        "below": "est < lo",
        "above": "hi < est",
        "off_center_low": "2*est < lo+hi",
        "off_center_high": "lo+hi < 2*est",
        "inside_significant": f"lo < {unit} ∧ {unit} < hi ∧ 20*p ≤ den",
        "outside_nonsignificant": f"(hi < {unit} ∨ {unit} < lo) ∧ den < 20*p",
        "small_p_normal": "lo < hi ∧ 392*est < 441*(hi-lo) ∧ -392*est < 441*(hi-lo) ∧ 100000*p ≤ den",
    }
    if tag in {"inside_significant", "outside_nonsignificant", "small_p_normal"}:
        op, value = row["p"]
        den, [(pl, ph)] = boxes([value])
        if op == "<":
            pl, ph = 0, (pl + ph) // 2
        if op == ">":
            pl, ph = (pl + ph) // 2, den
        suffix = f" (p den : Int) (hp : {pl}*k ≤ p ∧ p ≤ {ph}*k) (hd : den = {den}*k)"
    return (
        f"theorem ci_{row['pmid']}_{i}_{tag} (k est lo hi : Int) (hk : 0 < k) "
        f"(_he : {x}*k ≤ est ∧ est ≤ {y}*k) (_hl : {l}*k ≤ lo ∧ lo ≤ {u}*k) "
        f"(_hu : {v}*k ≤ hi ∧ hi ≤ {w}*k){suffix} : {claims[tag]} := by omega"
    )


def compile_batch(paths, output):
    documents = {}
    rows = []
    for path in sorted(paths):
        raw = path.read_bytes()
        pmid, digest, hits = scan(gzip.decompress(raw) if path.suffix == ".gz" else raw)
        if pmid in documents:
            if documents[pmid] != digest:
                raise ValueError("mixed editions")
            continue
        documents[pmid] = digest
        rows.extend(hits)
    proofs = []
    for i, row in enumerate(rows):
        for tag in row["flags"]:
            proofs.append(certificate(row, tag, i))
    output.mkdir(exist_ok=True, parents=True)
    (output / "Intervals.lean").write_text("\n".join(proofs) + "\n")
    (output / "receipts.json").write_text(
        json.dumps({"documents": documents, "rows": rows}, sort_keys=True)
    )
    return len(documents), len({r["pmid"] for r in rows}), len(rows), len(proofs)


if __name__ == "__main__":
    print(compile_batch([Path(x) for x in sys.argv[2:]], Path(sys.argv[1])))

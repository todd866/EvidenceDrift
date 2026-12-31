"""Audit two shell assemblages at specimen level. Usage in QAFZEH.md."""
from collections import Counter
from fractions import Fraction as F
import hashlib
from math import comb
from pathlib import Path
import re
import sys
import xml.etree.ElementTree as ET
import zipfile

import pymupdf

FILES = {
    "orig.pdf": ("https://in-africa.org/wp-content/uploads/2012/12/Bar-Yosef-Mayer-et-al-2009-JHE-shells-and-ochre-in-Middle-Pal-Qafzeh.pdf", "47822fa041d51f2d0307f692b9fd0e839a43a6e91e11b289f78890c8bf07cced"),
    "q.xml": ("https://pmc-oa-opendata.s3.amazonaws.com/PMC7343129.1/PMC7343129.1.xml", "d5f588b465a098c0f522a65b882d20c601482775302ef7ec7d7103dba9a51e32"),
    "s.docx": ("https://pmc-oa-opendata.s3.amazonaws.com/PMC7343129.1/pone.0234924.s001.docx", "3d410a3f3d035464be20ff29b1c10c042ff1bf5d09b09d79f7319236f319e33c"),
}


def text(node):
    return " ".join("".join(node.itertext()).split())


def earlier(path):
    with pymupdf.open(path) as doc:
        words = doc[4].get_text("words", sort=True)
        assert "41.5%" in doc[4].get_text()
    rows = {}
    layer = None
    for y in sorted(y for x, y, *rest in words if 59 < x < 62 and 116 < y < 273):
        def cell(lo, hi):
            return " ".join(w for x, h, _, _, w, *_ in words if lo < x < hi and abs(h-y) < 1)
        layer = cell(41, 44) or layer
        sid = cell(59, 62)
        assert sid not in rows and layer
        rows[sid] = (layer, cell(94, 97), cell(215, 217), cell(242, 244),
                     cell(282, 286) == "Natural")
    assert len(rows) == 10 and sum(r[4] for r in rows.values()) == 7
    return rows


def later(path, rows):
    doc = ET.parse(path)
    assert "none were perforated" in text(doc.find(".//body"))
    seen = set()
    marks = Counter()
    for tr in doc.findall(".//table-wrap//tbody/tr"):
        _, key, fibre, colour, contact = map(text, tr)
        sid, fig, layer = re.fullmatch(r"(\d+) \[(\d+), (X+[IV]+)\]", key).groups()
        assert rows[sid][:2] == (layer, fig) and rows[sid][4] and sid not in seen
        seen.add(sid)
        marks[fibre == "√", colour.startswith("√"), contact.startswith("√")] += 1
    assert len(seen) == 5
    return marks, seen


def older_site(path):
    with zipfile.ZipFile(path) as doc:
        w = ET.fromstring(doc.read("word/document.xml"))
    assert "diameter 0.46 mm" in text(w)
    data = []
    for row in w.find(".//{*}tbl").findall("{*}tr"):
        cells = list(map(text, row.findall("{*}tc")))
        if cells[0].startswith("Glycymeris"):
            data.append((cells[4], cells[1], "hole" in cells[3].lower()))
    assert len(data) == 4 and [u for u, _, h in data if h] == ["Unit 4"]
    return data


def run(root):
    for name, (_, digest) in FILES.items():
        assert hashlib.sha256((root/name).read_bytes()).hexdigest() == digest
    q = earlier(root/"orig.pdf")
    marks, seen = later(root/"q.xml", q)
    m = older_site(root/"s.docx")
    holes = [r for r in q.values() if r[4]]
    layers = Counter(r[0] for r in holes)
    sizes = [float(r[2]) for r in holes if r[2]]
    diam = [float(r[3]) for r in holes if r[3]]
    n = len(holes)
    print("Qafzeh natural holes by layer", sorted(layers.items()))
    print("recorded diameters", len(diam), min(diam), max(diam))
    print("fibre/colour/contact", sorted(marks.items()))
    print("wear-study layer counts", sorted(Counter(q[k][0] for k in seen).items()))
    print("unscored among seven", sorted(k for k in q if q[k][4] and k not in seen))
    print("height min-max Q", len(sizes), min(sizes), max(sizes))
    for keep in (True, False):
        group = [r for r in m if keep or r[0] != "Surface"]
        heights = [float(h) for _, h, _ in group if h]
        print("include surface", keep, "M heights", len(heights), min(heights), max(heights))
        print("Q taller pairs", sum(x > y for x in sizes for y in heights), "/", len(sizes)*len(heights))
        for tiny in (0, 1):
            k = sum(h for _, _, h in group)*tiny
            # One-sided fixed-margin tail. All n Q shells have holes.
            print("tiny counts", tiny, "Q", n, "of", n, "M", k, "of", len(group),
                  "tail", F(comb(n+k, n), comb(n+len(group), n)))
    for i in [1, len(layers), n]:
        print("independent draws", i, "all holes at .415", f"{.415**i:.7f}")


if __name__ == "__main__":
    if len(sys.argv) > 1:
        run(Path(sys.argv[1]))
    else:
        import subprocess
        import tempfile
        with tempfile.TemporaryDirectory() as d:
            for name, (url, _) in FILES.items():
                subprocess.run(["curl", "-fsSL", "--retry", "3", "--max-time",
                                "120", url, "-o", str(Path(d)/name)], check=True)
            run(Path(d))

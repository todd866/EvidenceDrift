"""Locate paragraph candidates for a cited PMID in JATS. Never infer endorsement."""
from pathlib import Path
import re
import sys
import unicodedata
import xml.etree.ElementTree as ET


def fold(text):
    decomposed = unicodedata.normalize("NFKD", text.casefold().replace("ı", "i"))
    return "".join(x for x in decomposed if not unicodedata.combining(x))


def locate(raw, pmid):
    root = ET.fromstring(raw)
    for el in root.iter():
        el.tag = el.tag.split("}")[-1]
    refs = root.findall(".//ref")
    targets = [r for r in refs if any((p.text or "").strip() == str(pmid)
               for p in r.findall(".//pub-id[@pub-id-type='pmid']"))]
    if len(targets) != 1:
        raise ValueError(f"expected one reference for PMID {pmid}, found {len(targets)}")
    target = targets[0]
    key = target.attrib["id"]

    def author_year(ref):
        return (fold(ref.findtext(".//surname", "").strip()), ref.findtext(".//year", "").strip())

    name, year = author_year(target)
    ambiguous = sum(author_year(r) == (name, year) for r in refs) > 1
    pat = None
    if name and re.fullmatch(r"\d{4}", year):
        pat = re.compile(r"(?<!\w)" + re.escape(name) +
                         r"(?:\s+et\s+al\.?)?\s*,?\s*\(?"+year+r"(?!\w)")
    for n, p in enumerate(root.findall(".//body//p"), 1):
        text = " ".join("".join(p.itertext()).split())
        if any(key in x.get("rid", "").split() for x in p.findall(".//xref[@ref-type='bibr']")):
            yield n, "linked", text
        elif pat and pat.search(fold(text)):
            yield n, "ambiguous" if ambiguous else "candidate", text


if __name__ == "__main__":
    for n, kind, text in locate(Path(sys.argv[1]).read_bytes(), sys.argv[2]):
        print(n, kind, text)

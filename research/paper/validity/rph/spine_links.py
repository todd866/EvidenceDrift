"""Verify citation locations in two versioned public XMLs. No patient data."""
import re
from urllib.request import urlopen
from xml.etree import ElementTree as ET

LINKS = [
    ("PMC13091908", "bibr16-21925682261444329", "compared to healthy patients"),
    ("PMC11188516", "CR29", "reduce the occurrence of surgical complications"),
]


def verify(xml, rid, phrase):
    root = ET.fromstring(xml)
    ref = root.find(f".//ref[@id='{rid}']")
    if ref is None or "comparison of outcomes in percutaneous fixation of traumatic fractures" not in (
        " ".join("".join(ref.itertext()).lower().split())
    ):
        raise ValueError("reference target changed")
    for p in root.findall(".//body//p"):
        for x in p.findall(".//xref"):
            if x.get("rid") == rid:
                x.text = "TARGET"
        sentences = re.split(r"(?<=[.!?])\s+(?=[A-Z])", " ".join("".join(p.itertext()).split()))
        if any(phrase in s and "TARGET" in s for s in sentences):
            return True
    raise ValueError("citation context changed")


if __name__ == "__main__":
    for key, rid, phrase in LINKS:
        url = f"https://pmc-oa-opendata.s3.amazonaws.com/{key}.1/{key}.1.xml"
        with urlopen(url, timeout=20) as response:
            print(key, rid, verify(response.read(), rid, phrase))

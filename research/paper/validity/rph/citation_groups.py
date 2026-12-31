"""Check linked study identities at the sentence level, separately from interpretation."""
from xml.etree import ElementTree as ET
from urllib.request import urlopen
import re

GROUPS = {
    "PMC13091908": ("compared to healthy patients", {
        "bibr16-21925682261444329": "34668427", "bibr17-21925682261444329": "23992936"}),
    "PMC11188516": ("reduce the occurrence of surgical complications", {
        "CR9": "36434588", "CR10": "34357408", "CR29": "34668427", "CR30": "34001172"}),
}


def verify_group(xml, phrase, links):
    doc = ET.fromstring(xml)
    for rid, pmid in links.items():
        ref = doc.find(f".//ref[@id='{rid}']")
        if ref is None or not any(x.text == pmid for x in ref.iter()):
            raise ValueError(f"unverified reference {rid}")
    for p in doc.findall(".//body//p"):
        for x in p.findall(".//xref[@ref-type='bibr']"):
            x.text = "@" + x.get("rid", "") + "@"
        for sentence in re.split(r"(?<=[.!?@])\s+(?=[A-Z])", " ".join("".join(p.itertext()).split())):
            if phrase in sentence and set(re.findall(r"@([^@]+)@", sentence)) == set(links):
                return True
    raise ValueError("check citation group or sentence boundary")


if __name__ == "__main__":
    for key, (phrase, links) in GROUPS.items():
        url = f"https://pmc-oa-opendata.s3.amazonaws.com/{key}.1/{key}.1.xml"
        with urlopen(url, timeout=25) as stream:
            xml = stream.read()
            if key == "PMC11188516":
                xml_robot = xml
            print(key, len(links), verify_group(xml, phrase, links))
    # The next sentence cites ref 9 alone. Verify both ends of the shift.
    print("individual attribution", verify_group(
        xml_robot, "while reducing bleeding, trauma, and postoperative complications",
        {"CR9": "36434588"}))
    with urlopen("https://pmc-oa-opendata.s3.amazonaws.com/PMC9694850.1/PMC9694850.1.xml",
                 timeout=25) as response:
        source = ET.fromstring(response.read())
    if not any("insufficient evidence to demonstrate a difference in perioperative complications"
               in " ".join("".join(p.itertext()).split()) for p in source.findall(".//body//p")):
        raise ValueError("check primary interpretation")
    print("primary qualification confirmed")

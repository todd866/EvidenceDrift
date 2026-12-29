"""A narrowly scoped source adapter for the reviewed allocation example.

The graph nominates the pair. Source-specific selectors recover the two
denominators. Only validated integers enter generated Lean syntax.
"""

import gzip
import json
import re
import sys
from dataclasses import dataclass
from hashlib import sha256
from pathlib import Path

from .citation_fetch import validate
from .citation_paths import identify, labels, text
from .lean_science import TABLE, decode, positive

SOURCE, REVIEW = 32054526, 36185607
SOURCE_PMC, REVIEW_PMC = "PMC7020560", "PMC9516230"
SOURCE_DOI = "10.1186/s13287-020-1570-9"
URL = "https://pmc-oa-opendata.s3.amazonaws.com/PMC7020560.1/PMC7020560.1.xml"
ORIGINAL = "35d5e949e6735c49d94238a59d16d77d4a5adbbaad32cb2a25d897709dd66b07"
REVIEWED = "75ee1a7278910f03c3d4041b9da868fcaed2ca961b9e67b86a4cc05c4ba2ea79"


@dataclass(frozen=True)
class Allocation:
    source: int
    citing: int
    available: int
    arms: tuple[int, ...]
    reported: int

    def lean(self):
        if (
            not 1 <= len(self.arms) <= 100
            or self.source == self.citing
            or not all(
                positive(v)
                for v in (
                    self.source,
                    self.citing,
                    self.available,
                    self.reported,
                    *self.arms,
                )
            )
        ):
            raise ValueError("invalid allocation")
        # Claims are testable, not assumed. A negative example must fail in Lean.
        name = f"allocation_{self.source}_{self.citing}"
        return (
            f"theorem {name} :\n"
            f"    ({list(self.arms)} : List Nat).sum = {self.reported} ∧\n"
            f"    {self.available} < {self.reported} := by decide\n"
        )


def extract(primary, review, rid):
    def unique(items):
        if len(items) != 1:
            raise ValueError("missing or ambiguous selector")
        return items[0]

    if identify(labels(review), SOURCE, SOURCE_DOI) != ("identified", rid):
        raise ValueError("reference mismatch")
    a = text(unique(primary.findall('.//sec[@id="Sec3"]/p[@id="Par14"]')))
    b = text(unique(primary.findall('.//sec[@id="Sec4"]/p[@id="Par15"]')))
    size = unique(
        re.findall(r"two sets of animal experiments, ([0-9]+) in each set\.", a)
    )
    body = unique(
        re.findall(
            r"The second set of animals was randomly divided into five groups: (.*?)\. The mode",
            b,
        )
    )
    counts = re.findall(r"\(n = ([0-9]+)\)", body)
    if len(counts) != 5 or re.findall(r"\(([0-9]+)\)", body) != list("12345"):
        raise ValueError("allocation syntax changed")
    row = unique(
        [
            x
            for x in review.findall('.//table-wrap[@id="T2"]//tr')
            if any(
                z.get("rid") == rid and z.get("ref-type") == "bibr"
                for z in x.findall("./td/xref")
            )
        ]
    )
    cells = row.findall("td")
    if len(cells) < 3 or "SD rats" not in text(cells[1]):
        raise ValueError("wrong study row")
    m = re.fullmatch(r"([0-9]+) \(([0-9]+)/Gs\)", text(cells[2]))
    if not m or set(counts) != {m[2]}:
        raise ValueError("unmatched per-group size")
    return Allocation(SOURCE, REVIEW, int(size), tuple(map(int, counts)), int(m[1]))


def generate(folder, primary):
    graph = (folder / "science.lsc").read_bytes()
    evidence = json.loads(gzip.decompress((folder / "receipts.json.gz").read_bytes()))
    if sha256(graph).hexdigest() != evidence["graph"]:
        raise ValueError("wrong graph")
    if not decode(graph)[1].get((SOURCE, REVIEW), 0) & TABLE:
        raise ValueError("table not located")
    rid = evidence["receipts"][f"{SOURCE}/{REVIEW}"][0]
    review = gzip.decompress((folder / "jats" / f"{REVIEW}.xml.gz").read_bytes())
    if (
        sha256(primary).hexdigest() != ORIGINAL
        or sha256(review).hexdigest() != REVIEWED
        or evidence["documents"][str(REVIEW)][1] != REVIEWED
    ):
        raise ValueError("unreviewed edition")
    a = validate(primary, SOURCE, {"pmc": SOURCE_PMC, "doi": SOURCE_DOI})
    b = validate(review, REVIEW, {"pmc": REVIEW_PMC, "doi": "10.7150/thno.73436"})
    claim = extract(a, b, rid)
    return claim.lean()


if __name__ == "__main__":
    print(generate(Path(sys.argv[1]), Path(sys.argv[2]).read_bytes()), end="")

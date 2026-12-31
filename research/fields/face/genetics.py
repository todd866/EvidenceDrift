"""Audit the nested regressions in supplementary Table 14. Aggregate results only."""

import hashlib
import re
import sys
from pathlib import Path

import pymupdf

source = Path(sys.argv[1])
assert (
    hashlib.sha256(source.read_bytes()).hexdigest()
    == "4ddcba000424fbe629ed2b18e1906e0a012c581bf904690e4d0aab36f5a18267"
)
pdf = pymupdf.open(source)
header = "rs3827760 rs7559271 rs2045323 rs12644248 rs1852985 rs17640804 rs927833"
print(
    "measure",
    "trait",
    "covariates",
    *header.split(),
    "joint",
    "conflict",
    sep="\t",
)
for page, kind, expected in [(46, "ordinal", 14), (47, "quantitative", 10)]:
    s = " ".join(pdf[page].get_text(sort=True).split())
    assert header in s
    table = s.split("All SNPs ")[-1]
    matches = re.findall(r"([A-Za-z ]+?) ((?:\d+\.\d\d ){8}\d+\.\d\d)", table)
    assert len(matches) == expected
    for name, row in matches:
        values = row.split()
        counts = [int(x.replace(".", "")) for x in values]
        # At printed precision, even opposite rounding errors can close only 0.01 points.
        conflict = max(counts[1:-1]) > counts[-1] + 1
        print(kind, name.strip(), *values, "yes" if conflict else "no", sep="\t")

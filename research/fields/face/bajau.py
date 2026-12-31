"""Recheck the discovery table, two-study arithmetic and four later MRI estimates."""
import gzip
import hashlib
import math
import re
import sys
from pathlib import Path

import pymupdf
from scipy.stats import combine_pvalues, norm

PDF = "0f458f3c1cf2cfc5f1d736dc2e11f2a16ca392c1c0959bb8ccf87531820a2164"
MRI = "6f8801add6a2b47d2d4f3049c5338aab4ef24bb958c546bd2f65c132c8e0d93d"
MARKERS = {"rs3008052", "rs2983527", "rs3008050", "rs3008049"}


def check(condition):
    if not condition:
        raise ValueError("Check input version or extraction")


def verify(file, digest):
    with open(file, "rb") as stream:
        check(hashlib.file_digest(stream, "sha256").hexdigest() == digest)


def fisher(a, b):
    check(0 < a <= 1 and 0 < b <= 1)
    product = a * b
    return product * (1 - math.log(product))


def discovery(pdf):
    verify(pdf, PDF)
    with pymupdf.open(pdf) as doc:
        table, discussion, methods = [
            " ".join(doc[i].get_text().split()) for i in (5, 8, 19)
        ]
    rows = re.findall(r"(rs\d+) \S+ [\d.]+ [\d.]+ (0\.\d+)", table)
    check(len(rows) == len(dict(rows)) == 25)
    p, lead = min((float(value), rs) for rs, value in rows)
    check(lead == "rs3008052" and "selected allele (T)" in methods)
    print("Table 1 minimum", lead, p, "x25", p * len(rows))
    group = discussion.split("We examined four SNPs:")[1].split(". ")[0]
    check(set(re.findall(r"rs\d+", group)) == MARKERS)
    check("rs3008049 is 2.79e\x0305" in discussion and "0.00073" in discussion)
    a = float(re.search(r"rs3008049 is present.*?p = (0\.\d+)", discussion)[1])
    b = float(re.search(r"0.05083 and p = (0\.\d+)", discussion)[1])
    result = fisher(a, b)
    check(math.isclose(result, combine_pvalues([a, b]).pvalue, rel_tol=1e-12))
    print("rs3008049", a, b, "product", f"{a*b:.9g}", "Fisher", f"{result:.10g}")
    for delta in (-5e-6, 5e-6):
        print("rounding endpoint", f"{fisher(a+delta, b+delta):.10g}")
    for k in (2, 25, 26, 50):
        print("Fisher x", k, f"{min(1, result*k):.9g}")


def extract(stream):
    header = next(stream).decode().split()
    ids = {rs.encode() for rs in MARKERS}
    rows = {}
    for line in stream:
        if line.partition(b"\t")[0] in ids:
            row = dict(zip(header, line.decode().split(), strict=True))
            rs = row["variant_id"]
            check(rs not in rows and row["chromosome"] == "6")
            rows[rs] = row
    check(rows.keys() == MARKERS)
    check(rows["rs3008052"]["effect_allele"] == "T")
    return rows


def mri(file):
    verify(file, MRI)
    with gzip.open(file) as stream:
        rows = extract(stream)
    print("GCST90016667 chr6 build37 EA/OA beta SE p_catalog p_normal CI95 CI_family95")
    for rs, r in sorted(rows.items()):
        b, se = float(r["beta"]), float(r["standard_error"])
        check(se > 0)
        p = 2 * norm.sf(abs(b / se))
        check(abs(p - float(r["p_value"])) < .01)
        print(rs, r["base_pair_location"], r["effect_allele"]+"/"+r["other_allele"],
              b, se, r["p_value"], f"{p:.4f}", end="")
        for k in (1, len(rows)):
            margin = se * norm.isf(.025/k)
            print(f" [{b-margin:.6f},{b+margin:.6f}]", end="")
        print()


if __name__ == "__main__":
    discovery(Path(sys.argv[1]))
    mri(Path(sys.argv[2]))

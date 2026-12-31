"""Noncommercial aggregate reanalysis of doi:10.1093/fsr/owad011 (CC BY-NC 4.0)."""

from hashlib import sha256
from io import BytesIO
from math import erfc, sqrt
import re
from subprocess import check_output
from xml.etree import ElementTree as ET
import openpyxl
import pymupdf
from scipy.stats import t

BASE = "https://pmc-oa-opendata.s3.amazonaws.com/PMC10265972.1/"


def fetch(name, digest):
    raw = check_output(["curl", "-fsSL", "--retry", "3", BASE + name])
    assert sha256(raw).hexdigest() == digest
    return raw


def sheet(n, digest):
    w = openpyxl.load_workbook(
        BytesIO(fetch(f"supplementary_table_s{n}_owad011.xlsx", digest)), read_only=True
    )
    rows = list(w.active.values)
    w.close()
    return rows


def clean(s):
    return "".join(s.split()).replace("−", "-").lower()


def pvalue(s):
    return float(clean(s).replace("×10", "e"))


def interval(s):
    digits = len(s.partition(".")[2])
    x = abs(float(s))
    half = 0.5 * 10 ** (-digits)
    return x - half, x + half


def tails(b, se):
    bl, bh = interval(b)
    sl, sh = interval(se)
    return erfc(bh / sl / sqrt(2)), erfc(bl / sh / sqrt(2))


def summary(ns, means, sds):
    n = sum(ns)
    x = sum(j * k for j, k in enumerate(ns)) / n
    y = sum(m * k for m, k in zip(means, ns)) / n
    xx = sum(k * (j - x) ** 2 for j, k in enumerate(ns))
    xy = sum(k * (j - x) * (m - y) for j, (k, m) in enumerate(zip(ns, means)))
    between = sum(k * (m - y) ** 2 for k, m in zip(ns, means))
    total = between + sum((k - 1) * s * s for k, s in zip(ns, sds))
    return xy / xx, xy * xy / xx / total, between / total


def main():
    xml = ET.fromstring(
        fetch(
            "PMC10265972.1.xml",
            "b7daf0acbca7d0c2640098cec929b0ffac9effced66c373d181cf841b3d64347",
        )
    )

    def table(num):
        return [
            ["".join(cell.itertext()).strip() for cell in row]
            for row in xml.findall(f".//table-wrap[@id='TB{num}']//tr")
        ]

    pdf = fetch(
        "PMC10265972.1.pdf",
        "08786776445254c569f27d6d0efb7f4997573adeb27cc74fc03b697a91af3c4d",
    )
    with pymupdf.open(stream=pdf, filetype="pdf") as doc:
        page = clean(doc[3].get_text())
    traits = sheet(
        1, "0cf13b75810f13c6b77ab012b8f8185a098b7a94c3548dc0c83a0f16584ee9cd"
    )
    (trait_row,) = [r for r in traits if r[0] == 25]
    assert trait_row[2] == "Brow ridge protrusion"
    print("S1", trait_row[:3])
    supp = sheet(2, "26319420e8c26d79db3e7eb944beb928cc2ee6b1a46eb4bdea2b9af4e6ed7f86")
    s2 = {(r[1], clean(r[4])): pvalue(r[6]) for r in supp if str(r[1]).startswith("rs")}
    print("S2 pairs", len(s2), "traits", len(set(k[1] for k in s2)))
    threshold = 0.05 / 8056211
    print("threshold", f"{threshold:.6g}", "85-trait sensitivity", f"{5e-8 / 85:.6g}")
    print("marker mainP S2P normal lower upper, lower t with 4174 df")
    leads = [row for row in table(2) if len(row) == 7 and row[1].startswith("rs")]
    assert len(leads) == 9
    for pos, rs, gene, allele, trait, effect, p in leads:
        b, se = clean(effect).split("±")
        low, high = tails(b, se)
        alt = s2.get((rs, clean(trait)))
        assert clean(rs + gene + allele + trait + effect + p) in page
        lower_t = 2 * t.sf(interval(b)[1] / interval(se)[0], 4174)
        print(rs, pvalue(p), alt, *[f"{x:.5g}" for x in (low, high, lower_t)])
    (row,) = [r for r in table(3) if r[0] == "rs453116"]
    groups = [re.findall(r"[0-9.]+", clean(s)) for s in row[5:8][::-1]]
    means, sds, ns = zip(*[(float(a), float(b), int(n)) for a, b, n in groups])
    print(
        "counts",
        ns,
        "total",
        sum(ns),
        "A frequency",
        round((ns[1] + 2 * ns[2]) / (2 * sum(ns)), 6),
    )
    print(
        "slope additive R2 grouped R2", *[round(v, 7) for v in summary(ns, means, sds)]
    )
    for i, j in [(1, 0), (2, 0), (2, 1)]:
        a, b = [sds[k] ** 2 / ns[k] for k in (i, j)]
        df = (a + b) ** 2 / (a * a / (ns[i] - 1) + b * b / (ns[j] - 1))
        margin = t.ppf(0.975, df) * sqrt(a + b)
        delta = means[i] - means[j]
        print(
            i,
            j,
            "Welch",
            *[round(float(x), 4) for x in (delta, delta - margin, delta + margin)],
        )
    panel = sheet(4, "44e77e13a7674c27f07faff2769fd4596a07266a9fa2ea1aeddd1ffd48460a1c")
    (freq,) = [r[3:] for r in panel if r[0] == "rs453116"]
    print("S4 A", list(zip(panel[2][3:], freq)))


if __name__ == "__main__":
    main()

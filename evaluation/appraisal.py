"""Audit printed ratios and reciprocal equivalence bands with exact arithmetic."""

import hashlib
import re
import subprocess
import sys
from fractions import Fraction
from pathlib import Path

# Table 19. Empagliflozin vs dapagliflozin, overall, hundredths.
ROWS = [
    ("kidney 1, 50%", 113, 88, 146),
    ("kidney 1, 40%", 123, 71, 220),
    ("kidney 2, 50%", 130, 78, 217),
    ("end-stage kidney disease", 105, 75, 146),
    ("heart failure admission, patients", 100, 83, 120),
    ("heart failure admission, rate", 146, 93, 232),
    ("CV death, patients", 97, 72, 130),
    ("CV death, rate", 90, 69, 118),
    ("heart failure admission or CV death, patients", 95, 83, 110),
    ("heart failure admission or CV death, rate", 98, 79, 121),
    ("MACE combined", 108, 91, 128),
    ("death, patients", 108, 91, 128),
    ("death, rate", 111, 91, 135),
]
OLD = "2e7349ee98ee3c34d067d71fe4d76ecaaf11d17b01ae082c6659432a5198cf60"
NEW = "80f46e93569bf82007d921c199dd36b3f91dcdc0577eeb103f4c40f7c7ccb4e4"


def band(lo, hi):
    if not 0 < lo <= hi:
        raise ValueError("interval")
    return max(Fraction(100, lo), Fraction(hi, 100))


def counts(rows, k):
    half = Fraction(1, 2)
    return {
        "guaranteed": sum(band(l - half, u + half) <= k for _, _, l, u in rows),
        "possible": sum(band(l + half, u - half) <= k for _, _, l, u in rows),
        "points": sum(band(p, p) <= k for _, p, l, u in rows),
        "intervals": sum(band(l, u) <= k for _, p, l, u in rows),
        "lower_only": sum(Fraction(100, l) <= k for _, p, l, u in rows),
        "upper_only": sum(Fraction(u, 100) <= k for _, p, l, u in rows),
    }


def pages(pdf, sha, *nums):
    if hashlib.sha256(pdf.read_bytes()).hexdigest() != sha:
        raise ValueError("edition changed")
    for n in nums:
        yield subprocess.check_output(
            [
                "pdftotext",
                "-layout",
                "-f",
                str(n),
                "-l",
                str(n),
                str(pdf.resolve()),
                "-",
            ],
            text=True,
        )


def check(old, new):
    a, b, c = pages(old, OLD, 199, 375, 376)
    if "0.86 (0.78 – 0.95)" not in a:
        raise ValueError("hospitalisation")
    cells = []
    for page in [b, c.split("CKD+T2D")[0]]:
        for line in page.splitlines():
            for m in re.finditer(r"(\d\.\d\d) \((\d\.\d\d), (\d\.\d\d)\)", line):
                if 82 <= m.start() <= 96:
                    cells.append(tuple(int(x.replace(".", "")) for x in m.groups()))
    if cells != [r[1:] for r in ROWS]:
        raise ValueError("inspect table layout")
    for n, page in zip([197, 284], pages(new, NEW, 197, 284)):
        s = " ".join(page.split())
        if s.count("0.91 (0.65, 0.78)") != 1:
            raise ValueError("inspect subgroup")
        row = page[page.index("Overall trial population") :].splitlines()
        if n == 197:
            col = row[0].index("0.68")
            cell = " ".join(" ".join(l[col : col + 14] for l in row[:3]).split())
        else:
            cell = "0.68 (0.78, 0.95)" if "0.68 (0.78, 0.95)" in row[0] else ""
        if cell != "0.68 (0.78, 0.95)":
            raise ValueError("inspect hospitalisation cell " + cell)


if __name__ == "__main__":
    if len(sys.argv) > 1:
        check(*map(Path, sys.argv[1:]))
    for k in (110, 120, 125, 130, 150, 200, 232):
        print(k, counts(ROWS, Fraction(k, 100)))

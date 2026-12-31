"""PRO-BONE trial, doi:10.1007/s11657-018-0543-4, CC BY 4.0. Aggregate checks."""

import re
from itertools import product
from math import sqrt
from subprocess import check_output
from hashlib import sha256
import pymupdf
from scipy.stats import t

BASE = "https://pmc-oa-opendata.s3.amazonaws.com/PMC6244891.1/PMC6244891.1."
SPORTS = ("swim", "football", "cycle")
FLOW = ((20, 19, 19, 18), (19, 18, 15, 15), (15, 13, 14, 12))


def fetch(ext, digest):
    raw = check_output(["curl", "-fsSL", "--retry", "3", BASE + ext])
    assert sha256(raw).hexdigest() == digest
    return raw


def source():
    lines = (
        fetch("txt", "7975e0b0516b534115d698072410455c3bb753cc505ab858379648edf90a8809")
        .decode()
        .splitlines()
    )
    pdf = fetch(
        "pdf", "5075f9746cce5ca896084ba22bc76e229657b54e08d1021aacca3ba22d7bdfda"
    )
    with pymupdf.open(stream=pdf, filetype="pdf") as doc:
        pages = ["".join(doc[k].get_text().split()) for k in (4, 6)]
    for line in lines:
        label, *cells = line.rstrip().split("\t")
        if label.startswith(("Total level ", "Total intervention (36")):
            assert all("".join(v.split()) in pages[0] for v in cells[-3:])
            yield (
                "jumps",
                [
                    tuple(map(int, re.findall(r"(\d+) \((\d+)\)", v)[0]))
                    for v in cells[-3:]
                ],
            )
        elif (
            label in ("TBLH BMC", "Leg BMC", "Arm BMC", "Bone stiffness")
            and len(cells) == 12
        ):
            assert all("".join(v.split()) in pages[1] for v in cells)
            groups = []
            for pre, post in zip(cells[::2], cells[1::2]):
                gain, lo, hi = map(
                    float, re.split("[ (–]+", post.replace("−", "-").rstrip(")"))
                )
                groups.append((float(pre.split()[0]), gain, lo, hi))
            yield label, groups


def dose(rows):
    means, sd = zip(*rows)
    return sum(means[:3]) - means[3], sd[3] - sum(sd[:3])


def relative(a, b, unit):
    bounds = [
        100 * ((a[1] + ga) / (a[0] + pa) - (b[1] + gb) / (b[0] + pb))
        for ga, pa, gb, pb in product((-unit / 2, unit / 2), repeat=4)
    ]
    return min(bounds), max(bounds)


def margin(a, b, unit):
    # Upper limit on the sum of two CI half widths after rounding.
    return (a[3] - a[2] + b[3] - b[2] + 2 * unit) / 2


def main():
    rows = list(source())
    assert len(rows) == 8 and all(x[0] == "jumps" for x in rows[:4])
    print("phase sum minus total mean, total SD minus sum of phase SDs")
    for sport, counts in zip(SPORTS, zip(*(r[1] for r in rows[:4]))):
        print(sport, *dose(counts))
    print(
        "outcome sport | adjusted difference, max margin, own-baseline percentage point range"
    )
    leg = []
    for label, groups in rows[4:]:
        unit = 0.1 if label == "Bone stiffness" else 1
        for sport, a, b, flow in zip(SPORTS, groups[::2], groups[1::2], FLOW):
            valid = all(lo <= g <= hi for _, g, lo, hi in (a, b))
            d = a[1] - b[1]
            print(
                label,
                sport,
                round(d, 2),
                round(margin(a, b, unit), 3) if valid else "invalid",
                *[round(x, 3) for x in relative(a, b, unit)],
            )
            if label == "Leg BMC":
                n, m, x, y = flow
                # Lower bound on SE if both adjusted means have nonpositive covariance
                critical = t.ppf(0.975, x + y - 5)
                se = (
                    sqrt(sum(((v[3] - v[2] - unit) / 2) ** 2 for v in (a, b)))
                    / critical
                )
                leg.append((d, se))
                print(
                    "min SE, equal adverse offset at tie",
                    round(se, 3),
                    round(d / ((n - x) / n + (m - y) / m), 2),
                )
    print(
        "swim minus football, max absolute z allowing rounding and nonpositive within-sport covariance"
    )
    print(
        leg[0][0] - leg[1][0],
        round(
            (abs(leg[0][0] - leg[1][0]) + 2) / sqrt(leg[0][1] ** 2 + leg[1][1] ** 2), 4
        ),
    )


if __name__ == "__main__":
    main()

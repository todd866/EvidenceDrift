"""Aggregate coalescence interval audit. No individual sequences or sample rows."""

import re
from decimal import Decimal
from hashlib import sha256
from io import BytesIO
from subprocess import check_output
from zipfile import ZipFile

import openpyxl

BASE = "https://pmc-oa-opendata.s3.amazonaws.com/PMC12662211.1/"


def intervals():
    raw = check_output(
        [
            "curl",
            "-fsSL",
            "--retry",
            "2",
            BASE + "sciadv.ady9493_data_s1_and_tables_s1_to_s3.zip",
        ]
    )
    assert (
        sha256(raw).hexdigest()
        == "f282c2b6a74b95ae176295888d053a01d519bb2d441229a08c2af5a4126b6ded"
    )
    with ZipFile(BytesIO(raw)) as z:
        w = openpyxl.load_workbook(
            BytesIO(z.read("ady9493_data_s1_and_tables_s1_to_s3.xlsx")),
            read_only=True,
            data_only=True,
        )
    tables = {}
    for clade in "MN":
        # Identifiers repeated in adjacent blocks. Match by label within each.
        pairs = (
            [(0, 3), (9, 12), (15, 18), (15, 23), (26, 29)]
            if clade == "M"
            else [(0, 3), (9, 12), (15, 18), (21, 24), (27, 30)]
        )
        rows = list(w["Table_S3_" + clade].values)[2:]
        for name in (
            ["L3", "M", "M14", "M15'16", "M27", "M28", "M29'Q", "M42a", "M42c"]
            if clade == "M"
            else ["N", "R", "S", "O", "P", "P5", "P6", "P7", "P8", "P11", "P12"]
        ):
            result = []
            for key, idx in pairs:
                (cell,) = [
                    r[idx] for r in rows if r[key] in (name, "tmrca(" + name + ")")
                ]
                mid, lo, hi = [
                    int(Decimal(x) * 100) for x in re.findall(r"\d+(?:\.\d+)?", cell)
                ]
                assert lo <= mid <= hi
                result.append((lo, hi))
            tables[name] = result
    w.close()
    return tables


def overlap(ranges):
    return max(a for a, b in ranges), min(b for a, b in ranges)


def show(pair):
    a, b = pair
    return f"{a / 100:.2f}..{b / 100:.2f}" if a <= b else "empty"


def audit(data):
    print(
        "ka | ML | rho | skyline | alternate skyline rate | constant size | overlap of first three"
    )
    for k, r in data.items():
        print(k, *map(show, r), show(overlap(r[:3])))
    children = ["P5", "P6", "P7", "P8", "P11", "P12"]
    local = ["S", "O", "M14", "M15'16", "M42a", "M42c"]
    print(
        "Conditional common arrival, ka | bounds using P children | also require other Australian branches after entry | youngest feasible date with 10 kyr of prior diversification"
    )
    for method, indices in [
        ("ML", [0]),
        ("rho", [1]),
        ("sky", [2]),
        ("alternate", [3]),
        ("constant", [4]),
        ("three", [0, 1, 2]),
        ("without ML", [1, 2]),
        ("without rho", [0, 2]),
        ("without sky", [0, 1]),
    ]:
        spans = {k: overlap([r[i] for i in indices]) for k, r in data.items()}

        def window(groups, cap, spans=spans):
            assert all(spans[k][0] <= spans[k][1] for k in groups + cap)
            return max(spans[k][0] for k in groups), min(spans[k][1] for k in cap)

        p = window(children, ["P"])
        both = window(children + local, ["P", "M", "N"])
        print(method, show(p), show(both), f"{(both[0] - 1000) / 100:.2f}")
    common = {k: overlap(r[:3]) for k, r in data.items()}
    for group in (children, children + local):
        floor = max(common[k][0] for k in group)
        print(
            "floor",
            floor / 100,
            "set by",
            [k for k in group if common[k][0] == floor],
            "next",
            max(common[k][0] for k in group if common[k][0] < floor) / 100,
        )
        for t in (4700, 5050, 5100, 6000, 6500):
            print(
                "proposed ka",
                t / 100,
                "minimum prior branching kyr",
                max(0, floor - t) / 100,
                "minimum P entry delay kyr",
                max(0, t - common["P"][1]) / 100,
            )


if __name__ == "__main__":
    audit(intervals())

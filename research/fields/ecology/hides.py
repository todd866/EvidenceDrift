"""Aggregate proximity checks on two archaeological specimen tables."""

from collections import Counter
from hashlib import sha256
from itertools import combinations
from math import comb, dist
import re
from subprocess import check_output
import pymupdf

URL = "https://pmc-oa-opendata.s3.amazonaws.com/PMC8478944.1/mmc1.pdf"
PIN = "c268999ca7d31b593c854f1194f4d185bb369fe82bb2bb186277f13bfc276fe8"


def read():
    raw = check_output(["curl", "-fsSL", "--retry", "2", "--max-time", "60", URL])
    assert sha256(raw).hexdigest() == PIN
    pdf = pymupdf.open(stream=raw, filetype="pdf")

    def rows(pages):
        out = {}
        for i in pages:
            text = " ".join(pdf[i].get_text().split())
            for row in re.split(r"(?=[A-Z]\d{1,2}-\d)", text):
                if not re.match(r"[A-Z]\d{1,2}-\d", row):
                    continue
                cells = row.split()
                assert cells[0] not in out
                out[cells[0]] = (
                    cells[1] == "spatulate",
                    cells[-4].upper(),
                    tuple(map(float, cells[-3:])),
                )
        return out

    tools, marks = rows([6, 7]), rows([8])
    assert len(tools) == 62 and len(marks) == 16
    return tools, marks


def check(tools, marks):
    for group in (tools, marks):
        print("layers", sorted(Counter(v[1] for v in group.values()).items()))
    layer = "IV-2"
    assert {v[1] for v in tools.values() if v[0]} == {layer}
    ((anchor, (_, _, point)),) = [(k, v) for k, v in marks.items() if v[1] == layer]
    assert anchor == "G22-101"
    local = {k: v for k, v in tools.items() if v[1] == layer}
    print("spatulate entries", sum(v[0] for v in local.values()), "of", len(local))
    for label, remove in [
        ("raw", ()),
        ("refit", ("G22-312",)),
        ("other endpoint", ("G22-303",)),
        ("drop pair", ("G22-303", "G22-312")),
        ("refit and omit short", ("G22-312", "F21-194")),
    ]:
        for dim in [3, 2]:
            ranked = sorted(
                (dist(point[:dim], pos[:dim]), is_spat, k.split("-")[0])
                for k, (is_spat, _, pos) in local.items()
                if k not in remove
            )
            selected = [i for i, (_, yes, _) in enumerate(ranked, 1) if yes]
            n, m = len(ranked), len(selected)
            lead = next(i for i, (_, yes, _) in enumerate(ranked) if not yes)
            assert len(set(d for d, _, _ in ranked)) == n
            choices = list(combinations(range(1, n + 1), m))
            early = sum(c[:lead] == tuple(range(1, lead + 1)) for c in choices)
            assert early == comb(n - lead, m - lead)
            total = sum(sum(c) <= sum(selected) for c in choices)

            def by_square(c):
                return Counter(ranked[i - 1][2] for i in c)

            same = [c for c in choices if by_square(c) == by_square(selected)]
            within = sum(sum(c) <= sum(selected) for c in same)
            print(
                label,
                dim,
                "nearest",
                f"{ranked[0][0]:.4f}",
                "first other",
                f"{ranked[lead][0]:.4f}",
                "run",
                lead,
                early,
                "of",
                len(choices),
                "rank sum",
                sum(selected),
                total,
                "of",
                len(choices),
                "matched",
                within,
                "of",
                len(same),
            )
            if dim == 3 and label == "raw":
                print(
                    "ordering radius metres",
                    f"{(ranked[lead][0] - ranked[lead - 1][0]) / 4:.6f}",
                )
                print(
                    "order", *(f"{d:.3f}{'S' if yes else 'O'}" for d, yes, _ in ranked)
                )
                print(
                    "same square",
                    sum(s == "G22" for _, _, s in ranked),
                    sum(s == "G22" and yes for _, yes, s in ranked),
                )


if __name__ == "__main__":
    check(*read())

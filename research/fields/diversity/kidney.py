"""Reconstruct published GO over-representation tails from aggregate tables."""

import sys
from collections import Counter
from fractions import Fraction
from hashlib import sha256
from math import comb
from pathlib import Path

import openpyxl

SHA = "36502c78fbf0968fd7164f7f2b175c2a87503a00ca961b652e0e02ece9c6bd22"


def tail(N, n, K, k):
    lo = max(k, n + K - N, 0)
    return Fraction(
        sum(comb(K, j) * comb(N - K, n - j) for j in range(lo, min(n, K) + 1)),
        comb(N, n),
    )


def recover(rows, limit):
    # For each possible effective list size the expected overlap
    # pins down the background size to much better than one gene.
    K, expect = rows[0][4], float(rows[0][6])
    for n in range(1, limit + 1):
        N = round(n * K / expect)
        if N < max(n, max(x[4] for x in rows)):
            continue
        if not all(abs(n * x[4] / N - float(x[6])) < 1e-10 for x in rows):
            continue
        errors = [abs(float(tail(N, n, x[4], x[5])) - float(x[8])) for x in rows]
        if max(errors) < 1e-10:
            yield N, n, max(errors)


def genes(row):
    return frozenset(row[11].split(";"))


def audit(path):
    if sha256(Path(path).read_bytes()).hexdigest() != SHA:
        raise ValueError("unexpected data file")
    book = openpyxl.load_workbook(path, read_only=True, data_only=True)
    sites = list(book.worksheets[10].values)[1:]
    assert len({r[:2] for r in sites}) == len(sites) == 490
    assert all((r[12] == "YES") == (r[6] == r[7] == r[8] == 1) for r in sites)
    print(
        "sheet sites unique_gene_IDs N n max_abs_p_error sets union_genes repeated_set_sizes FDR_range"
    )
    for idx in range(11, 15):
        subset = [r for r in sites if idx == 11 or r[idx] == "YES"]
        rows = list(book.worksheets[idx].values)[3:18]
        assert all(r[1].startswith("GO:") and r[5] == len(genes(r)) for r in rows)
        assert len({r[1] for r in rows}) == 15
        ids = {r[11] for r in subset if r[11]}
        ((N, n, error),) = recover(rows, len(subset))
        groups = Counter(map(genes, rows))
        union = set.union(set(), *groups)
        assert union <= {r[9] for r in subset}
        fdr = [float(r[9]) for r in rows]
        print(
            idx,
            len(subset),
            len(ids),
            N,
            n,
            f"{error:.2e}",
            len(groups),
            len(union),
            sorted(groups.values(), reverse=True),
            min(fdr),
            max(fdr),
        )
        if idx == 12:
            renal = [
                r
                for r in rows
                if any(key in r[2] for key in ["ureteric", "nephr", "renal", "kidney"])
            ]
            assert len(renal) == 13 and all(
                genes(r) == {"DCHS1", "GREB1L", "KIF26B"} for r in renal
            )
            assert rows[7][2] == "response to nutrient" and genes(rows[7]) == {
                "ADSL",
                "SCAP",
                "SHANK2",
                "SLC6A4",
            }
            print("renal ranks", *[i + 1 for i, r in enumerate(rows) if r in renal])
            for lost in range(3):
                ps = [float(tail(N, n - lost, r[4], r[5] - lost)) for r in renal]
                print(
                    "remove",
                    lost,
                    "nominal p range",
                    f"{min(ps):.7f}",
                    f"{max(ps):.7f}",
                    "below .05",
                    sum(p < 0.05 for p in ps),
                )
        if idx == 13:
            crest = [genes(r) for r in rows if "neural crest" in r[2]]
            print(
                "neural crest rows",
                len(crest),
                "shared",
                sorted(frozenset.intersection(*crest)),
                "union",
                sorted(frozenset.union(*crest)),
            )
    book.close()


if __name__ == "__main__":
    audit(sys.argv[1])

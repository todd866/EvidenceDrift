"""Aggregate-only sensitivity check on S13. Supply the temporary workbook path."""

import sys
from collections import Counter
from hashlib import sha256
from pathlib import Path

import python_calamine as pc

DISPLAY = [
    (169, 1494),
    (155, 1370),
    (100, 884),
    (84, 743),
    (77, 681),
    (61, 539),
    (61, 539),
    (49, 433),
    (47, 416),
    (38, 336),
    (33, 292),
    (29, 256),
    (28, 248),
    (23, 203),
    (23, 203),
    (19, 168),
    (13, 115),
    (13, 115),
    (12, 106),
    (4, 35),
]


def compatible(count, pct, n):
    # Reported pct in hundredths of one percent. Positive half-up rounding.
    return (2 * pct - 1) * n <= 20000 * count < (2 * pct + 1) * n


def audit(f):
    assert sha256(f.read_bytes()).hexdigest().startswith("bf2eafd5c04e")
    book = pc.CalamineWorkbook.from_path(str(f))
    print(
        "compatible",
        [n for n in range(169, 1423) if all(compatible(x, p, n) for x, p in DISPLAY)],
    )
    t = book.get_sheet_by_index(0).to_python()
    first = [row for row in t[4:] if isinstance(row[0], float)]
    t = book.get_sheet_by_index(1).to_python()
    assert t[0][2:4] == ["fall_id", "pat_id"]
    second = [row for row in t[1:] if row[0] != ""]
    print(
        "rows",
        len(first),
        len(second),
        "distinct stays",
        len({r[2] for r in second}),
        "ID multiplicities",
        Counter(Counter(r[3] for r in second).values()),
    )
    for j, k in [(4, 11), (26, 60), (48, 354), (70, 501)]:

        def qualifying(rows, col):
            return sum(row[col + 1 : col + 22].count(1) > 3 for row in rows)

        assert qualifying(first, j) == qualifying(second, k)
        grouped = {}
        for row in second:
            grouped.setdefault(row[3], []).append(row[k + 1 : k + 22].count(1) > 3)
        print(
            t[0][k],
            "observed",
            sum(any(x != "" for x in row[j + 1 : j + 22]) for row in first),
            "qualifying",
            qualifying(first, j),
            "one stay bounds",
            sum(map(all, grouped.values())),
            sum(map(any, grouped.values())),
            "blood window",
            sum(row[k + 1 : k + 1 + int(row[10])].count(1) > 3 for row in second),
        )


if __name__ == "__main__":
    audit(Path(sys.argv[1]))

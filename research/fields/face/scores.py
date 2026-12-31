import hashlib
import sys
import xml.etree.ElementTree as ET
from pathlib import Path
import pymupdf

from itertools import product, combinations_with_replacement

patterns = sorted(
    {(abs(a - b), abs(a - c), abs(b - c)) for a, b, c in product(range(5), repeat=3)}
)


def solve(rows):
    valid = [p for p in patterns if all(k < len(r) and r[k] for k, r in zip(p, rows))]
    # solve for counts of all-different first, rest are (0,k,k) etc
    special = [p for p in valid if 0 not in p]
    for counts in product(
        *(range(1 + min(r[k] for r, k in zip(rows, p))) for p in special)
    ):
        rem = [list(r) + [0] * (5 - len(r)) for r in rows]
        for p, n in zip(special, counts):
            for r, k in zip(rem, p):
                r[k] -= n
        for i in range(1, 5):
            col = [r[i] for r in rem]
            if sum(col) % 2 or 2 * max(col) > sum(col):
                break
            for r in rem:
                r[0] -= sum(col) // 2 - r[i]
        else:
            if min(r[0] for r in rem) >= 0 and len({r[0] for r in rem}) == 1:
                yield rem[0][0], sum(counts)


# Figure 5 panel centres in the original embedded image. Denominators
# transcribed from the labels. GL and SM, AB then AC then BC.
BARS = [
    [(141, 30, 625, 45), (1173, 30, 625, 46), (657, 854, 1447, 45)],
    [(713, 30, 625, 50), (1745, 30, 625, 50), (1229, 854, 1447, 50)],
]
PALETTE = [
    (248, 118, 109),
    (163, 165, 0),
    (0, 191, 125),
    (0, 176, 246),
    (231, 107, 243),
]


def read(pdf, xml):
    for f, h in [
        (pdf, "6007fc848c9bebf10e0b348ee6cb340e5c799fad1ae8a0c74465912aaf53ffe7"),
        (xml, "b0bbaa56a185cbf501d5eff893e187827c4989af3710a7abbe9e6bc8818ba93e"),
    ]:
        if hashlib.sha256(Path(f).read_bytes()).hexdigest() != h:
            raise ValueError("Check article version")
    with pymupdf.open(pdf) as doc:
        image = pymupdf.Pixmap(doc, 109)
    assert (image.width, image.height) == (2032, 1625)
    table = ET.parse(xml).findall(".//table-wrap")[3]
    rows = [["".join(c.itertext()) for c in r] for r in table.iter("tr")]
    for trait, bars in zip(("GL", "SM"), BARS):
        i = 2 * rows[0].index(trait)
        yield (
            trait,
            rows[1][i + 1],
            {r[i]: float(r[i + 1]) for r in rows[2:]},
            [digitize(image, *bar) for bar in bars],
        )


def digitize(image, x, y0, y1, n):
    # Nearest legend colour on nine central vertical lines.
    values = set()
    for col in range(x - 4, x + 5):
        counts = [0] * 5
        for y in range(y0, y1):
            rgb = image.pixel(col, y)
            j = min(
                range(5),
                key=lambda j: sum((a - b) ** 2 for a, b in zip(rgb, PALETTE[j])),
            )
            counts[j] += 1
        values.add(tuple(round(c * n / (y1 - y0)) for c in counts))
    assert len(values) == 1 and sum(next(iter(values))) == n
    return values.pop()


def trim(row, n):
    # All possible histograms restricted to the common n specimens.
    for lost in product(*(range(min(k, sum(row) - n) + 1) for k in row)):
        if sum(lost) == sum(row) - n:
            yield tuple(k - v for k, v in zip(row, lost))


def bounds(rows):
    for n in range(min(map(sum, rows)), 0, -1):
        if sum(map(sum, rows)) - 2 * n > 50:
            break
        possibilities = {
            outcome
            for sub in product(*(trim(r, n) for r in rows))
            for outcome in solve(sub)
        }
        yield n, sorted(possibilities)


def band_bounds(rows):
    # A span of three or more always crosses the 3/4 cut.
    # Every nonzero span can be placed across the cut.
    margins = set()
    for n, possible in bounds(rows):
        assert len(possible) > 0
        if all(sum(r[3:]) == 0 for r in rows):
            margins.add((n, 0, n - min(t for t, _ in possible)))
        else:
            assert n == 50 and all(sum(r) == 50 for r in rows)
            # For these bars only. Each span-three case has all three different
            # or ties at one end. Obtain its attainable minimum by enumeration.
            margins.add((n, min(forced(rows)), n - min(t for t, _ in possible)))
    return sorted(margins)


def forced(rows):
    for k in range(1, 1 + sum(sum(r[3:]) for r in rows)):
        for group in combinations_with_replacement(
            [p for p in patterns if max(p) >= 3], k
        ):
            reduced = [list(r) for r in rows]
            for p in group:
                for r, v in zip(reduced, p):
                    r[v] -= 1
            if all(min(r) >= 0 and not sum(r[3:]) for r in reduced) and any(
                solve(reduced)
            ):
                yield k


if __name__ == "__main__":
    for trait, size, ks, rows in read(*sys.argv[1:]):
        print(
            trait,
            "table BC",
            size,
            "same observer CT, between readers CT, bone vs CT",
            ks["CC"],
            ks["CC*"],
            ks["BC"],
        )
        print("AB AC BC counts by absolute score difference", rows)
        for n, out in bounds(rows):
            print(n, "(all agree, all different)", out)

        print(trait, "(common, min and max crossing 3/4)", band_bounds(rows))

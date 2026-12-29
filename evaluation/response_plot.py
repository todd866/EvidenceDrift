"""Check Figure 4 of PMC10805537 against Table 4 and trial PMID 32334845."""

from fractions import Fraction as F
from hashlib import sha256

IMAGE = "3689cf66a6d381a581603808e465ca973d79431217aaa72fce1eb867be2c9f7d"
# Pixel centres, experimental and control rates in basis points
ROWS = ((328, 6100, 5220), (332, 6230, 6040), (268, 4048, 2174), (345, 6667, 6053))


def check():
    results = []
    for x, e, c in ROWS:
        position = F(160 * (x - 149), 469)
        error = abs(position - F(e, 100)) * 469 / 160
        if error >= 1:
            raise ValueError("off by at least one pixel")
        ratio = F(e * (10000 - c), c * (10000 - e))
        results.append((position, ratio))
    if round(F(17, 42) * 10000) != ROWS[2][1] or round(F(5, 23) * 10000) != ROWS[2][2]:
        raise ValueError("different response rates")
    return results


def centres(raw):
    from io import BytesIO

    from PIL import Image

    if sha256(raw).hexdigest() != IMAGE:
        raise ValueError("unexpected figure")
    img = Image.open(BytesIO(raw)).convert("L")
    result = []
    for y in (115, 204, 293, 382):
        # Only the diamond is tall enough to cross nine dark pixels.
        columns = [
            x
            for x in range(152, 619)
            if sum(img.getpixel((x, j)) < 100 for j in range(y - 10, y + 11)) >= 9
        ]
        if not columns or max(columns) - min(columns) > 14:
            raise ValueError("ambiguous marker")
        result.append((min(columns) + max(columns)) / 2)
    return result


if __name__ == "__main__":
    import sys
    from pathlib import Path

    print([(round(float(p), 1), round(float(q), 2)) for p, q in check()])
    if len(sys.argv) > 1:
        print(centres(Path(sys.argv[1]).read_bytes()))

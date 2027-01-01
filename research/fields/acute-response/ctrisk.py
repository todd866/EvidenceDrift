"""Figure 10H. Fixed PDF pixels, explicit manual mark selection and KM sensitivity."""

from pathlib import Path
from urllib.request import urlopen
from hashlib import sha256
import pymupdf
import numpy as np

name = "PMC12376455.1.pdf"
raw = (
    Path(name).read_bytes()
    if Path(name).exists()
    else urlopen(
        "https://pmc-oa-opendata.s3.amazonaws.com/PMC12376455.1/" + name, timeout=60
    ).read()
)
assert (
    sha256(raw).hexdigest()
    == "3195bd0c1a4c00c0609777b697af70f64f60abe2177d604c3a0212cb309ebccf"
)
doc = pymupdf.open(stream=raw, filetype="pdf")
assert "1.20 (0.34–1.18" in " ".join(doc[25].get_text().split())
assert 397 in [x[0] for x in doc[23].get_images()]
pix = pymupdf.Pixmap(doc, 397)
im = np.frombuffer(pix.samples, np.uint8).reshape(2540, 1761, 3)[2020:].astype(float)
blue = im[:, :, 2] - im[:, :, 0]


def line(x):
    y = np.where(blue[130:320, x] > 30)[0] + 130
    return y.min(), y.max(), np.average(y, weights=blue[y, x])


for x in [772, 799, 805, 831, 853, 861, 882, 948]:
    print("step sample", x, line(x))
print("axis ticks", np.where(im[130:465, 705].mean(1) < 135)[0] + 130)
# Candidate ticks identified visually, not an automated censor classifier.
for group in [[808, 818, 837], [875, 897, 904], [977, 986, 993, 1025, 1074, 1093]]:
    for x in group:
        low, high, _ = line(x)
        assert high - low >= 6
        print("tick", x, low, high)
# Sensitivity only. Nominal calibrated axis, one step per listed jump, no entry.
# Track twice the vertical distance from zero as an exact fraction.
from fractions import Fraction


def witness(tol, marks):
    def walk(i, left, height):
        if i == 8:
            return [] if left >= marks[-1] else None
        target = 2 * (451 - [158, 171, 183, 196, 214, 232, 250, 287][i])
        for n in range(left - marks[i], 0, -1):
            for d in range(1, n + 1):
                value = height * (n - d) / n
                if value < target - 2 * tol:
                    break
                if value > target + 2 * tol:
                    continue
                rest = walk(i + 1, n - d, value)
                if rest is not None:
                    return [(n, d)] + rest
        return None

    return walk(0, 27, Fraction(609))


for t in [1, 2, 3, 4, 5]:
    print(
        "pixel allowance",
        t,
        "subset",
        witness(t, [0, 0, 0, 2, 1, 0, 0, 3, 6]),
        "ignore ticks",
        witness(t, [0] * 9),
    )

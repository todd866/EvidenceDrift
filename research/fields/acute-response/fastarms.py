"""FAST-Forward nodal descriptive tables. Python, PyMuPDF, NumPy. Aggregate data."""

import numpy as np
from pathlib import Path
import pymupdf, re
from fractions import Fraction as F
from hashlib import sha256
from urllib.request import urlopen
from itertools import product

url = "https://repository.icr.ac.uk/bitstreams/2d5693ce-d8dc-42c2-94ed-7b0936cb76be/download"
data = (
    Path("icr.pdf").read_bytes()
    if Path("icr.pdf").exists()
    else urlopen(url, timeout=60).read()
)
assert (
    sha256(data).hexdigest()
    == "d84a35b7f9fbc07ee9f85462604a4c7936f7651ef4b0e924c67c47cf61a83dd3"
)
doc = pymupdf.open(stream=data, filetype="pdf")


def extract(start):
    lines = [
        s.strip()
        for i in (start - 1, start)
        for s in doc[i].get_text().splitlines()
        if s.strip()
    ]
    ns = [int(m[1]) for s in lines if (m := re.match(r"N\s*=\s*(\d+)", s))]
    idx = [i for i, s in enumerate(lines) if s == "Not at all"]
    assert len(idx) == 10 and len(ns) == 20 and ns[:10] == ns[10:]
    for q, i in enumerate(idx):
        answers = []
        for label in ["Not at all", "A little", "Quite a bit", "Very much", "Missing"]:
            if lines[i] != label:
                assert q == 5 and label == "Missing"
                i = lines.index(label, i)
            vals = lines[i + 1 : i + 11]
            assert all(re.fullmatch(r"\d+(?:\s*\(<?\d+\))?", x) for x in vals)
            answers.append([int(re.match(r"[0-9]+", x)[0]) for x in vals])
            i += 11
        for k, counts in enumerate(zip(*answers)):
            if sum(counts) != ns[k]:
                gaps.append((start, q, k, counts, ns[k]))
        yield list(zip(*answers[:4]))


def tails(c):
    return [F(sum(c[j:]), sum(c)) for j in (1, 2, 3)]


def details(x, y):
    d = [b - a for a, b in zip(tails(x), tails(y))]

    def flip(R):
        return sum(min(z, z * R) for z in d) < 0 < sum(max(z, z * R) for z in d)

    return [min(d) < 0 < max(d), flip(2), flip(4), sum(d) * d[1] < 0], d


# Random allocation of each pooled item table conditional on response counts.
def benchmark(x, y):
    pooled = np.array(x) + np.array(y)
    u = rng.multivariate_hypergeometric(pooled, sum(x), size=30000)
    d = np.cumsum(((pooled - u) * sum(x) - u * sum(y))[:, ::-1], axis=1)[:, :3]
    return np.mean(
        (np.minimum(d, 2 * d).sum(1) < 0) & (np.maximum(d, 2 * d).sum(1) > 0)
    )


def score(d, w):
    return sum(z * u for z, u in zip(d, w)) / sum(w)


rng = np.random.default_rng(20270102)
gaps = []
for base in (135, 137):
    out = []
    for start in (base, base + 4):
        for q, cols in enumerate(extract(start)):
            for k in (2, 4, 6, 8):
                x, y = cols[k : k + 2]
                flags, d = details(x, y)
                corners = [score(d, w) for w in product((1, 2), repeat=3)]
                assert flags[1] == (min(corners) < 0 < max(corners))
                clean = not any(
                    p == start and i == q and j in (k, k + 1) for p, i, j, _, _ in gaps
                )
                out.append((flags, d, clean, benchmark(x, y)))
                if flags[1] and clean:
                    print(
                        "reversible",
                        start,
                        q + 1,
                        k // 2,
                        [round(float(z) * 100, 2) for z in d],
                        round(float(sum(d) / 3) * 100, 2),
                    )
                if k == 8 and start == base and q in (0, 6):
                    print("example", x, y, d)
    assert len(out) == 80
    for subset in (out, [v for v in out if v[2]]):
        print(
            "page, n, crossing, R2, R4, threshold opposite",
            base,
            len(subset),
            list(map(sum, zip(*(v[0] for v in subset)))),
        )
        print(
            "one common doubling of first step",
            sum(score(d, (2, 1, 1)) * sum(d) < 0 for _, d, _, _ in subset),
        )
        print("expected R2 under random division", sum(v[3] for v in subset))
        print(
            "largest absolute linear contrast among R2 flips",
            max(abs(float(sum(d) / 3)) for f, d, _, _ in subset if f[1]),
        )
for p, q, k, counts, n in gaps:
    print("header gap", p, q + 1, k, counts, n)

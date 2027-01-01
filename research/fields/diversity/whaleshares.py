"""Aggregate margins only. Litvin et al. TP511, Tables 1-5 and 2-9."""

from hashlib import sha256
from pathlib import Path
from itertools import product
import sys
import pymupdf
import numpy as np
from scipy.optimize import milp, LinearConstraint
from scipy.sparse import csc_matrix

PIN = "e20b8133c2ccda0b97a537338df6bfbac7591d5683f51fe9a372b501a7a72629"
LABELS = {
    "All resources": 59,
    "Marine mammals": 61,
    "Bowhead whale": 61,
    "Beluga whale": 61,
    "Caribou": 60,
}
N = 61


def count(p):
    # one decimal percent -> tenths of a percent
    v = int(p.replace(".", ""))
    (k,) = [i for i in range(N + 1) if abs(1000 * i - N * v) * 2 < N]
    return k


def read(path):
    assert sha256(Path(path).read_bytes()).hexdigest() == PIN
    with pymupdf.open(path) as doc:

        def page(n):
            return " ".join(doc[n - 1].get_text().split())

        assert "Households surveyed 61" in page(28)
        assert "permanent households 144" in page(28)
        return {
            name: tuple(map(count, page(n).split(name + " ", 1)[1].split()[:5]))
            for name, n in LABELS.items()
        }


def patterns(data):
    # U A H R G. H implies A. G,R,H imply U. Attempts may fail.
    states = [
        s
        for s in product((0, 1), repeat=5)
        for u, a, h, r, g in [s]
        if h <= a and max(h, r, g) <= u
    ]
    # Identical margins on nested flags force identical membership.
    options = [
        [
            s
            for s in states
            if (row[0] != row[3] or s[0] == s[3]) and (row[1] != row[2] or s[1] == s[2])
        ]
        for row in data.values()
    ]

    def children(parent, i):
        return [s for s in options[i] if all(a <= b for a, b in zip(s, parent))]

    return np.array(
        [
            tot + sea + bow + bel + car
            for tot in options[0]
            for sea in children(tot, 1)
            for bow, bel, car in product(
                children(sea, 2), children(sea, 3), children(tot, 4)
            )
        ],
        dtype=int,
    )


def targets(X):
    tot, sea, bow, bel, car = np.split(X.T, 5)
    both = bow[4] * bel[4]
    exchange = both * bow[3] * bel[3]
    outside = 1 - sea[1]
    return {
        "bowhead receive and give without bowhead attempt": bow[4]
        * bow[3]
        * (1 - bow[1]),
        "bowhead receive and give without marine attempt": bow[4] * bow[3] * outside,
        "give both whales": both,
        "receive and give both whales": exchange,
        "receive and give both without marine harvest": exchange * (1 - sea[2]),
        "receive and give both without marine attempt": exchange * outside,
        "also give caribou": exchange * outside * car[4],
        "give both whales and caribou": both * car[4],
        "give both whales and harvest caribou": both * car[2],
    }


def bounds(data):
    X = patterns(data)
    A = np.vstack([np.ones(len(X), dtype=int), X.T])
    rhs = np.array([N, *sum(data.values(), ())])
    con = LinearConstraint(csc_matrix(A), rhs, rhs)

    def solve(v, sign):
        result = milp(
            sign * v, integrality=1, constraints=con, options={"mip_rel_gap": 0.0}
        )
        assert result.success
        weights = np.rint(result.x).astype(int)
        assert min(weights) >= 0 and np.array_equal(A @ weights, rhs)
        assert abs(result.fun - sign * (v @ weights)) < 1e-6
        return int(v @ weights)

    return {name: (solve(v, 1), solve(v, -1)) for name, v in targets(X).items()}


if __name__ == "__main__":
    data = read(sys.argv[1])
    print("Use attempt harvest receive give")
    for k, v in data.items():
        print(k, *v)
    print("Minimum maximum in 61 surveyed households")
    for name, pair in bounds(data).items():
        print(*pair, name)

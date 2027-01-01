"""Revisit one frontal region using public association results and reference genotypes."""

import re
import sys
from pathlib import Path
from hashlib import sha256
import numpy as np
from scipy.stats import chi2
import pymupdf
from pyliftover import LiftOver
from orbitvault import read
from phasecheck import chromosome, fetch, panels, ld
from vaultlookup import lookup

TARGET = "rs10923781"
LEAD = "rs3936018"


def markers(root):
    a, b, _ = read(root)
    (locus,) = [x[9] for x in a if x[2] == TARGET]
    block = [x for x in a if x[9] == locus]
    assert len(block) == 18 and all(x[0] == 1 for x in block)
    path = root / "vault.pdf"
    assert (
        sha256(path.read_bytes()).hexdigest()
        == "78745abf34783c896d58558d364ba5557576a974270f0e9031fb6f649592a349"
    )
    with pymupdf.open(path) as doc:
        table = " ".join(doc[8].get_text().split())
    pos, u, v, neglog = re.search(
        LEAD + r" 1 (\d+) (\w) (\w) \S+ \d+ 11 (\S+)", table
    ).groups()
    for name, pin in [
        (
            "chain.gz",
            "3830230bea2d5850e61b088edb25ec667eeb08df555a53ec3ac25c2a3542302d",
        ),
        (
            "reverse.gz",
            "14a712e8e147d9fc8e9d87d51977b46f6f8ddb93efbe5d0843d86b6205f587b1",
        ),
    ]:
        assert sha256((root / name).read_bytes()).hexdigest() == pin
    lift = LiftOver(str(root / "chain.gz"))
    reverse = LiftOver(str(root / "reverse.gz"))

    def convert(chain, p):
        ((c, y, strand, _),) = chain.convert_coordinate("chr1", p - 1)
        assert c == "chr1" and strand == "+"
        return y + 1

    old = {
        x[2]: (x[1], set(x[7:9]))
        for x in block
        if all(z in set("ACGT") for z in x[7:9])
    }
    old[LEAD] = (convert(reverse, int(pos)), {u, v})
    new = {rs: ("1", convert(lift, x), a, None) for rs, (x, a) in old.items()}
    assert new[LEAD][1] == int(pos) and len(old) == 17
    assert all(convert(reverse, y) == old[k][0] for k, (_, y, _, _) in new.items())
    print(
        "locus, rows, excluded non-SNVs",
        locus,
        len(block),
        *[x[2] for x in block if x[2] not in old],
    )
    return old, new, float(neglog)


def study(root, old, new, z):
    s, acc, p = lookup(root, new, 11)
    assert s == 11 and abs(-np.log10(p[LEAD]) - z) < 0.0051
    print(s, acc, "marker, signed distance to published lead, P")
    for key in sorted(p, key=p.get):
        print(key, new[key][1] - new[LEAD][1], f"{p[key]:.7g}")

    return p


def reference(old):
    labels = {
        k: p.decode()
        for k, p, *_ in [
            s.split()
            for s in fetch(
                "integrated_call_samples_v3.20130502.ALL.panel"
            ).splitlines()[1:]
        ]
    }
    assert set(labels.values()) == panels
    alleles = {}
    calls = chromosome("1", [(p, rs) for rs, (p, a) in old.items()], labels, alleles)
    assert all(set(alleles[k]) == old[k][1] for k in calls)
    assert set(calls) == set(old)
    print("reference markers", len(calls))
    for k in calls:
        if k == TARGET:
            continue
        vals = [ld(calls[k][p], calls[TARGET][p]) for p in sorted(panels)]
        vals = [v for v in vals if v is not None]
        print(
            k,
            len(vals),
            *[f"{v:.5f}" for v in (min(vals), np.median(vals), max(vals))],
            sum(v >= 0.9 for v in vals),
        )
    return calls


def dosage(calls, key, panel):
    x = np.frombuffer(calls[key][panel], dtype=np.uint8).astype(float) - 48
    return x.reshape(-1, 2).sum(1)


def strength(calls, first, second):
    pairs = []
    supported = []
    for p in sorted(panels):
        xy = np.array([dosage(calls, k, p) for k in (first, second)])
        copies = xy.sum(axis=1)
        if min(np.minimum(copies, 2 * xy.shape[1] - copies)) >= 20:
            supported.append(len(pairs))
        xy -= xy.mean(axis=1, keepdims=True)
        pairs.append(xy @ xy.T)

    def corr(m):
        return m[0, 1] / np.sqrt(m[0, 0] * m[1, 1])

    vals = [abs(corr(m)) for m in pairs if m[0, 0] * m[1, 1] > 0]
    print(
        "absolute dosage r",
        first,
        second,
        len(vals),
        *[
            f"{v:.6f}"
            for v in (min(vals), np.median(vals), max(vals), abs(corr(sum(pairs))))
        ],
    )
    subset = [abs(corr(pairs[i])) for i in supported if np.prod(np.diag(pairs[i])) > 0]
    print(
        "both minor counts >=20, n and maximum absolute r",
        len(subset),
        f"{max(subset):.6f}",
    )
    return abs(corr(sum(pairs))), max(vals)


def tail(a, b, r, cosine, df):
    # a and b are lengths, signs absorbed in the cosine.
    assert -1 <= cosine <= 1 and 0 <= r < 1
    q = ((b - r * a) ** 2 + 2 * r * a * b * (1 - cosine)) / (1 - r * r)
    return chi2.sf(q, df)


def sensitivity(p, rs, pooled, max_r):
    for df in (38, 32, 65):
        a, b = [np.sqrt(chi2.isf(p[k], df)) for k in (LEAD, rs)]
        print(rs, "df, lengths", df, f"{a:.6f}", f"{b:.6f}")
        for r in [0.05, 0.1, 0.2, 0.3, 0.4, pooled, max_r] if df == 38 else [pooled]:
            if r >= 1 - 1e-12:
                print("perfect reference correlation, conditional model singular")
                continue
            print(
                "abs r, upper tails parallel, orthogonal",
                f"{r:.6f}",
                *[f"{tail(a, b, r, t, df):.5g}" for t in (1, 0)],
            )


if __name__ == "__main__":
    root = Path(sys.argv[1])
    old, new, z = markers(root)
    p = study(root, old, new, z)
    calls = reference(old)
    for rs in [TARGET, "rs55696509", "rs61806207"]:
        r = strength(calls, LEAD, rs)
        sensitivity(p, rs, *r)

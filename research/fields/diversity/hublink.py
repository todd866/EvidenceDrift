"""Linked neutral segments for a synthetic, two-source ranking exercise."""

from pathlib import Path
import sys
import numpy as np
import msprime
from hubsim import setup, inputs, local

N = 1024
LENGTH = 3000000
SIZES = [1, 1, 1, 4, 10, 10, 10] + [3, 8, 2, 9] * 2


def prepare(root, alternate):
    d, v = setup(root, 2)
    if alternate:
        d["BEA"].growth_rate = v["r_BEA"]
    shares = inputs(root)[1]
    local(d, v, shares)
    pops = ["KOS", "TIA", "UST", "SUN", "EEA", "AFR3", "BEA"] + [
        w + str(i) + "mix" for w in ("WEA", "WEA2") for i in range(4)
    ]
    return d, [
        msprime.SampleSet(n, population=p, ploidy=2) for n, p in zip(SIZES, pops)
    ]


def counts(g):
    # One random allele per individual per site integrated over random calls.
    widths = np.array(SIZES) * 2
    assert g.shape[1] == sum(widths)
    a = (
        np.add.reduceat(g, np.r_[0, widths.cumsum()[:-1]], axis=1).astype(float)
        / widths
    )
    return np.column_stack((a.T @ a[:, :3], a.sum(0)))


def block(params, seed):
    d, samples = params
    ts = msprime.sim_ancestry(
        sequence_length=LENGTH,
        demography=d,
        samples=samples,
        recombination_rate=1e-8,
        random_seed=seed,
    )
    mts = msprime.sim_mutations(
        ts,
        rate=1.25e-8,
        model=msprime.BinaryMutationModel(),
        discrete_genome=False,
        random_seed=seed + 1000000,
    )
    return counts(mts.genotype_matrix()), [ts.num_trees, mts.num_sites]


def batch(args):
    root, start, end = args
    a, b = prepare(root, False), prepare(root, True)
    data = []
    for i in range(start, end):
        data.append([block(p, 6700000 + i * 2 + j) for j, p in enumerate([a, b])])
        if (i + 1) % 128 == 0:
            print(i + 1, flush=True, file=sys.stderr)
    return data


def generate(root, out, n=N):
    from concurrent.futures import ProcessPoolExecutor

    with ProcessPoolExecutor(max_workers=4) as pool:
        data = [
            x
            for part in pool.map(
                batch, [(root, i, min(i + 64, n)) for i in range(0, n, 64)]
            )
            for x in part
        ]
    np.savez(
        out,
        counts=np.array([[r[0] for r in pair] for pair in data]),
        totals=np.array([[r[1] for r in pair] for pair in data]),
    )


if __name__ == "__main__":
    generate(
        Path(sys.argv[1]), sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else N
    )

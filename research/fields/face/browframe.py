"""Static transfer of the same stiffness changes to increasingly large CT crops."""

import numpy as np
from cvxopt import cholmod, matrix, spmatrix
from scipy.ndimage import label
from scipy.sparse import tril
from browenergy import choose
from browpairs import SPACING
from hashlib import sha256
from io import BytesIO
from subprocess import check_output
import tarfile
from voxel import stiffness, brick, CORNERS


def load_region():
    raw = check_output(
        [
            "curl",
            "-qfsSL",
            "--retry",
            "3",
            "--max-time",
            "120",
            "https://graphics.stanford.edu/data/voldata/CThead.tar.gz",
        ]
    )
    assert (
        sha256(raw).hexdigest()
        == "b176037ed1bde45eaff3b94fce1e02037680c515009df5bf00747210b449bbfa"
    )
    with tarfile.open(fileobj=BytesIO(raw)) as archive:
        region = []
        for i in range(20, 73):
            frame = np.frombuffer(
                archive.extractfile(f"CThead.{i}").read(), dtype=">u2"
            ).reshape(256, 256)
            region.append(frame[15:245, 28:185])
    return np.stack(region).transpose(2, 1, 0)


def factor(A):
    low = tril(A, format="coo")
    m = spmatrix(low.data, low.row, low.col, size=A.shape)
    L = cholmod.symbolic(m)
    cholmod.numeric(m, L)

    def inverse(b):
        out = matrix(b)
        cholmod.solve(L, out)
        return np.array(out)

    return inverse


def crop(raw, r, depth=215, w=None):
    if w is None:
        w = r
    mask = raw[42 - w : 119 + w, 15 : 15 + depth, 9 - r : 17 + r] > 1500
    comp, n = label(mask)
    assert n > 0
    cells = np.argwhere(comp == comp[w + 38, mask[w + 38, :, r + 4].argmax(), r + 4])
    assert mask[w + 38, :, r + 4].any()
    return cells - [w, 0, r]


def loads(nodes):
    x, y, z = nodes.T
    f = np.zeros((len(nodes) * 3, 3))
    for j, s in enumerate([18, 38, 58]):
        for a in range(s - 4, s + 5):
            for h in range(2, 7):
                ids = np.flatnonzero((x == a) & (z == h))
                f[3 * ids[y[ids].argmin()] + 1, j] = 1 / 45
    return f


def changed(inverse, K, B, u, f):
    # Fixed point iteration in the original stiffness norm, contraction <= 0.2.
    v = u
    for _ in range(16):
        v = u - 0.2 * inverse(B @ v)
        if abs(K @ v + 0.2 * (B @ v) - f).max() < 1e-10:
            break
    assert abs(K @ v + 0.2 * (B @ v) - f).max() < 1e-9
    return 1 - (f * v).sum(0) / (f * u).sum(0)


def show(title, v):
    print(title, *(f"{x:.4f}" for x in v))


def solve(raw, r, held, reference=None):
    cells = crop(raw, r)
    nodes, index = np.unique(
        (cells[:, None, :] + CORNERS).reshape(-1, 3), axis=0, return_inverse=True
    )
    elements = index.reshape(-1, 8)
    A, dofs = stiffness(elements, SPACING)
    x, y, z = nodes.T
    fixed = (x == -r) | (x == 77 + r)
    if held:
        fixed |= (z == -r) | (z == 8 + r)
    active = np.repeat(~fixed, 3)
    F = loads(nodes)
    assert not F[~active].any()
    targets = nodes[F[1::3].sum(1) > 0]
    if reference is not None:
        np.testing.assert_array_equal(targets, reference[0])
    f = F[active]
    K = A[active, :][:, active].tocsr()
    inverse = factor(K)
    u = inverse(f)
    assert abs(K @ u - f).max() < 1e-9
    c = (f * u).sum(0)
    U = np.zeros_like(F)
    U[active] = u
    du = U[dofs]
    frac = (du * (brick(SPACING) @ du)).sum(1) / c
    np.testing.assert_allclose(frac.sum(0), 1, rtol=1e-8)
    assert frac.min() > -1e-12
    lookup = {tuple(cell): i for i, cell in enumerate(cells)}
    original = np.array([lookup[tuple(cell)] for cell in crop(raw, 0)])
    eligible = np.zeros(len(cells), bool)
    eligible[original] = True
    eligible &= (cells[:, 0] >= 8) & (cells[:, 0] < 69)
    assert eligible.sum() == 3233
    print("added slices each side, held, bricks", r, held, len(cells))
    show("compliance", c)
    show("original energy %", 100 * frac[original].sum(0))
    plans = [choose(v, eligible, 323) for v in (frac[:, 1], frac.mean(1))]
    old = (
        plans
        if reference is None
        else [np.array([lookup[tuple(p)] for p in group]) for group in reference[1]]
    )
    print("retained centre, mix", *[len(set(i) & set(j)) for i, j in zip(plans, old)])

    def evaluate(group):
        extra, _ = stiffness(elements[group], SPACING)
        extra.resize(A.shape)
        change = changed(inverse, K, extra[active, :][:, active], u, f)
        share = frac[group].sum(0)
        assert np.all(change >= share / 6 - 1e-8) and np.all(change <= share / 5 + 1e-8)
        return change * 100

    forward = choose(-cells[:, 1], eligible, 323)
    show("forward %", evaluate(forward))
    for name, pair in [("transfer", old), ("refit", plans)]:
        if name == "refit" and reference is None:
            continue
        a, b = map(evaluate, pair)
        show(name + " centre %", a)
        show(name + " mix %", b)
        side = (b - a)[[0, 2]].mean()
        middle = (a - b)[1]
        if min(side, middle) <= 0:
            show("side advantage mix, central advantage centre", [side, middle])
            continue
        show(
            "crossover %, centre minus mix at 60%",
            [100 * side / (side + middle), 0.6 * middle - 0.4 * side],
        )
    return targets, [cells[i] for i in plans]


if __name__ == "__main__":
    raw = load_region()
    for depth in (56, 215):
        for r in (0, 2, 4, 8):
            w = 2 * r if depth == 56 else r
            x, y, z = crop(raw, r, depth, w).T
            counts = [sum(x == -w), sum(x == 76 + w), sum(y == depth - 1)]
            print("depth, extra slices, end counts, back", depth, r, *counts)
            if depth == 215:
                assert min(counts[:2]) > 0 and counts[2] == 0 and min(y) > 0
    base = solve(raw, 0, False)
    for r in (0, 2, 4, 8):
        for held in (False, True):
            if r or held:
                solve(raw, r, held, base)

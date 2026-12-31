"""Static linear elasticity on a public CT segmentation. Unit spacing assumed."""

import hashlib
import sys
from itertools import product
from pathlib import Path

import numpy as np
import pyamg
from scipy import ndimage, sparse
from scipy.sparse.linalg import cg

DIGEST = "2760a714b935a93790da4d1f53810a9c80b7b9c167d1e1881d6e0fa20105ee40"
CORNERS = np.array(list(product([0, 1], repeat=3)))


def material(nu=0.3):
    # Unit Young's modulus, engineering shear strains.
    lam, mu = nu / ((1 + nu) * (1 - 2 * nu)), 1 / (2 * (1 + nu))
    c = np.diag([2 * mu] * 3 + [mu] * 3)
    c[:3, :3] += lam
    return c


def strain(at, spacing):
    sign = 2 * CORNERS - 1
    gradients = np.empty((8, 3))
    for j in range(3):
        others = [i for i in range(3) if i != j]
        gradients[:, j] = (
            sign[:, j]
            * np.prod(1 + sign[:, others] * at[others], axis=1)
            / (4 * spacing[j])
        )
    b = np.zeros((6, 24))
    for j in range(3):
        b[j, j::3] = gradients[:, j]
    for j, (a, beta) in enumerate([(0, 1), (1, 2), (2, 0)], 3):
        b[j, a::3] = gradients[:, beta]
        b[j, beta::3] = gradients[:, a]
    return b


def brick(spacing, nu=0.3):
    k = np.zeros((24, 24))
    for at in (2 * CORNERS - 1) / np.sqrt(3):
        b = strain(at, spacing)
        k += b.T @ material(nu) @ b * np.prod(spacing) / 8
    return k


def mesh(path):
    assert hashlib.sha256(Path(path).read_bytes()).hexdigest() == DIGEST
    mask = np.load(path, allow_pickle=False)
    assert mask.shape == (125, 85, 108) and np.array_equal(np.unique(mask), [0, 1])
    labels, _n = ndimage.label(mask)
    sizes = np.bincount(labels.ravel())[1:]
    assert sorted(sizes.tolist()) == [1, 1, 59895]
    voxels = np.argwhere(labels == 1 + sizes.argmax())
    nodes, index = np.unique(
        (voxels[:, None, :] + CORNERS).reshape(-1, 3), axis=0, return_inverse=True
    )
    elements = index.reshape(-1, 8)
    return nodes, elements, voxels + 0.5


def rigid(points):
    modes = np.zeros((len(points), 3, 6))
    modes[:, :, :3] = np.eye(3)
    modes[:, :, 3:] = np.cross(
        np.eye(3), (points - points.mean(axis=0))[:, None, :]
    ).transpose(0, 2, 1)
    return modes.reshape(-1, 6)


def stiffness(elements, spacing):
    dofs = (3 * elements[:, :, None] + np.arange(3)).reshape(-1, 24).astype(np.int32)
    k = brick(spacing)
    a = sparse.coo_matrix(
        (
            np.tile(k.ravel(), len(dofs)),
            (np.repeat(dofs, 24, axis=1).ravel(), np.tile(dofs, (1, 24)).ravel()),
        )
    ).tocsr()
    return a, dofs


def run(path, spacing=(1.0, 1.0, 1.0), cap=100):
    nodes, elements, centres = mesh(path)
    x, y, z = nodes.T
    fixed = (z >= cap) & (y < 22)
    front = (y >= 81) & (abs(x - 62) <= 8) & (z <= 22)
    assert (fixed & (x < 62)).any() and (fixed & (x > 62)).any() and front.any()
    free = ~fixed
    active = np.repeat(free, 3)
    print(
        "spacing",
        spacing,
        "cap",
        cap,
        "nodes",
        len(nodes),
        "fixed",
        fixed.sum(),
        "contact",
        front.sum(),
        flush=True,
    )
    a, dofs = stiffness(elements, spacing)
    k = a[active, :][:, active].tobsr(blocksize=(3, 3))
    basis = rigid(nodes[free] * spacing)
    pre = pyamg.smoothed_aggregation_solver(
        k, B=basis, symmetry="symmetric", max_coarse=300
    ).aspreconditioner()

    # Matched vertical load pair for a chewing control. Equal weights on each side.
    def patch(region):
        left, right = region & (x < 62), region & (x >= 62)
        assert left.any() and right.any() and not (region & fixed).any()
        return 0.5 * (left / left.sum() + right / right.sum())

    elevator = patch((y >= 10) & (y < 22) & (z >= 37) & (z < 53))
    molar = patch((y >= 49) & (y < 58) & (z >= 34) & (z <= 41))
    solutions = []
    # Approximate body inclination from inferior border in the sagittal projection.
    anterior = np.array([0, 1, -0.65]) / np.hypot(1, 0.65)
    superior = np.array([0, 0.65, 1]) / np.hypot(1, 0.65)
    for axis in (1, 2, 3):
        f = np.zeros((len(nodes), 3))
        if axis == 3:
            f[:] = (elevator - molar)[:, None] * superior
        else:
            f[front] = (anterior if axis == 1 else superior) / front.sum()
        rhs = f[free].ravel()
        u, info = cg(k, rhs, M=pre, rtol=1e-8, maxiter=600)
        assert info == 0 and np.linalg.norm(k @ u - rhs) < 1.1e-8 * np.linalg.norm(rhs)
        displacement = np.zeros(3 * len(nodes))
        displacement[active] = u
        reaction = (a @ displacement).reshape(-1, 3) - f
        assert np.linalg.norm(reaction[fixed].sum(0) + f.sum(0)) < 1e-6
        solutions.append(displacement)
    # Centre von Mises stress, unit resultant. The report omits the contact at the front. Chewing patches intersect body and ramus.
    x, y, z = centres.T
    parts = {
        "anterior": (y >= 56) & (y < 75),
        "body": (y >= 30) & (y < 56),
        "ramus": (y < 30) & (z < 75),
        "neck": (y < 25) & (z >= 75) & (z < 92),
    }
    print("case", " ".join(parts), "(99th percentile x1000)")
    for name, slope in [("front", 0), ("up", 0.5), ("down", -0.5), ("chew", None)]:
        u = (
            solutions[2]
            if slope is None
            else (-solutions[0] + slope * solutions[1]) / np.hypot(1, slope)
        )
        stress = u[dofs] @ (material() @ strain(np.zeros(3), spacing)).T
        vm = np.sqrt(
            0.5
            * np.sum((stress[:, :3] - np.roll(stress[:, :3], 1, axis=1)) ** 2, axis=1)
            + 3 * np.sum(stress[:, 3:] ** 2, axis=1)
        )
        print(
            name,
            *(f"{1000 * np.quantile(vm[m], 0.99):.4f}" for m in parts.values()),
            flush=True,
        )


if __name__ == "__main__":
    for cap in (100, 96):
        run(sys.argv[1], cap=cap)
    # Isovolumetric changes in breadth, with compensating depth.
    for factor in (0.9, 1.1):
        run(sys.argv[1], (factor, 1 / factor, 1.0))

"""Access to a shore cell through alternative drainage outlets."""

import struct
import subprocess
import sys
from collections import Counter, defaultdict
from heapq import heappop, heappush
from itertools import combinations
from math import cos, radians
from pathlib import Path

import numpy as np

from reaches import distance, paths
from shelfarea import R, grid, levels, ocean


def forest(binary, z, step):
    lat = np.deg2rad(32.5) + (np.arange(len(z)) + 0.5) * step / R
    area = np.broadcast_to((step**2 * np.cos(lat))[:, None], z.shape)
    raw = subprocess.check_output(
        [binary, "--parents"],
        input=struct.pack("=ii", *z.shape)
        + z.astype("=f8").tobytes()
        + area.astype("=f8").tobytes(),
    )
    return np.frombuffer(raw, "=f8", count=z.size).reshape(z.shape), np.frombuffer(
        raw, "=i4", offset=z.size * 8
    )


def outlet(i, parent, wet):
    for _ in range(len(parent)):
        if wet[i]:
            return i
        if parent[i] == i:
            return None
        i = int(parent[i])
    raise ValueError("routing cycle")


def steps(i, land, cols, step, limit):
    costs = {i: 0}
    todo = [(0, i)]
    dx = step * np.cos(np.deg2rad(35))
    while todo:
        d, k = heappop(todo)
        if d > costs[k]:
            continue
        yield k, d
        for shift, c in ((-cols, step), (cols, step), (-1, dx), (1, dx)):
            j = k + shift
            if not 0 <= j < len(land) or not land[j]:
                continue
            if abs(shift) == 1 and k // cols != j // cols:
                continue
            if d + c <= limit and d + c < costs.get(j, np.inf):
                costs[j] = d + c
                heappush(todo, (d + c, j))


def alternatives(base, z, ca, parent, step, high, h, size, back, w):
    sea = ocean(z, h)
    shore = ((z > h) & (distance(sea, step) <= 1) & (w > 0)).ravel()
    src = ((ca >= size) & (z > high) & (distance(ocean(z, high), step) >= back)).ravel()
    dry = (z > high).ravel()
    land = (z > h).ravel()
    wet = sea.ravel()
    cols = z.shape[1]
    # Each option links one base cell and one eligible drainage outlet.
    options = defaultdict(set)
    mouths = {}
    for i in np.flatnonzero(base).tolist():
        ids = set()
        for j, _ in steps(i, dry, cols, step, 1):
            if src[j]:
                if j not in mouths:
                    mouths[j] = outlet(j, parent, wet)
                ids.add((mouths[j], j))
        assert ids and all(s is not None for s, j in ids)
        for k, d in steps(i, land, cols, step, 10):
            if shore[k]:
                options[k].update((i, s, d, j) for s, j in ids)
    return options


def separated(ids, cols, step, threshold):
    dx = step * cos(radians(35))
    locations = [divmod(i, cols) for i in ids]
    return any(
        ((x - v) * dx) ** 2 + ((y - u) * step) ** 2 >= threshold**2
        for (y, x), (u, v) in combinations(locations, 2)
    )


def losses(weights, cols):
    """Maximum disconnected area for each number of closed outlets.

    Sweep west to east. Credit a shore group when its last outlet
    is decided. Forget a decision once no later group needs it.
    """
    ids = sorted(set().union(*weights), key=lambda i: (i % cols, i))
    pending = list(weights)
    states = {(0, frozenset()): 0.0}
    for i in ids:
        last = [g for g in pending if max(g, key=lambda j: (j % cols, j)) == i]
        pending = [g for g in pending if g not in last]
        needed = set().union(*pending)
        updated = {}
        for (k, chosen), amt in states.items():
            for shut in [0, 1]:
                new = chosen | {i} if shut else chosen
                key = (k + shut, new & needed)
                value = amt + sum(weights[g] for g in last if g <= new)
                updated[key] = max(value, updated.get(key, 0.0))
        states = updated
    return [states[k, frozenset()] for k in range(len(ids) + 1)]


def verify_cut(weights, cut, curve):
    """Independent binary optimisation on the two sides of the threshold."""
    from scipy.optimize import Bounds, LinearConstraint, milp

    ids = sorted(set().union(*weights))
    n = len(ids)
    m = n + len(weights)
    # First n decisions close outlets. A later indicator earns area
    # only if it is <= every closure indicator required for that group.
    rows = []
    for j, g in enumerate(weights):
        for i in g:
            row = np.zeros(m)
            row[n + j] = 1
            row[ids.index(i)] = -1
            rows.append(row)
    cost = np.r_[np.zeros(n), -np.array(list(weights.values()))]
    for k in (cut - 1, cut):
        fit = milp(
            cost,
            integrality=np.ones(m),
            bounds=Bounds(0, 1),
            constraints=[
                LinearConstraint(rows, -np.inf, 0),
                LinearConstraint(np.r_[np.ones(n), np.zeros(m - n)], k, k),
            ],
            options={"mip_rel_gap": 0.0},
        )
        assert fit.success and abs(fit.fun + curve[k]) < 1e-6


def variability(weights):
    # Under independent fair closures the joint probability of losing
    # two areas depends on the union of their outlet sets.
    return (
        sum(
            a * b * (0.5 ** len(i | j) - 0.5 ** (len(i) + len(j)))
            for i, a in weights.items()
            for j, b in weights.items()
        )
        ** 0.5
    )


def summary(options, cols, step, w, km):
    weights = w.ravel()
    mass = Counter()
    single = Counter()
    grouped = Counter()
    pairs = Counter()
    active = set()
    for k, edges in options.items():
        bs = {i for i, s, d, j in edges if d <= km}
        outlets = {s for i, s, d, j in edges if d <= km}
        points = {j for i, s, d, j in edges if d <= km}
        if not outlets:
            continue
        active.update(outlets)
        a = float(weights[k])
        grouped[frozenset(outlets)] += a
        mass["all"] += a
        mass["bases"] += a * (len(bs) > 1)
        mass["spread"] += a * separated(bs, cols, step, 2)
        far = separated(points, cols, step, 2)
        mass["points"] += a * far
        mass["shared"] += a * (far and len(outlets) == 1)
        mass["water"] += a * (len(outlets) > 1)
        mass["wide"] += a * separated(outlets, cols, step, 2)
        mass["closure"] += a * 0.5 ** len(outlets)
        if len(outlets) == 1:
            single[next(iter(outlets))] += a
            if len({s for i, s, d, j in edges if d <= 10}) > 1:
                mass["rescued"] += a
        if len(outlets) == 2:
            pairs[tuple(sorted(outlets))] += a
    mass["one"] = max(single.values(), default=0)
    mass["two"] = max(
        (
            single[i] + single[j] + pairs[i, j]
            for i, j in combinations(sorted(active), 2)
        ),
        default=mass["one"],
    )
    assert mass["one"] <= mass["two"] <= mass["all"] + 1e-8
    assert mass["shared"] <= mass["points"] + 1e-8
    assert mass["rescued"] + mass["water"] <= mass["all"] + 1e-8
    curve = losses(grouped, cols)
    assert np.allclose(
        [curve[1], curve[2], curve[-1]], [mass["one"], mass["two"], mass["all"]]
    )
    cut = next(i for i, v in enumerate(curve) if 2 * v >= mass["all"])
    verify_cut(grouped, cut, curve)
    mass["sd"] = variability(grouped)
    mass["cut"] = cut
    mass["before"] = curve[cut - 1]
    mass["after"] = curve[cut]
    return mass, active


def report(root, binary, factor):
    z, w, step = grid(root, factor)
    ca, parent = forest(binary, z, step)
    seq = [levels(root)[a][0] for a in range(95, 106)]
    for base, (size, back) in zip(
        paths(z, w, step, ca, seq), [(100, 1), (25, 1), (500, 1), (100, 3)], strict=True
    ):
        for h in [seq[5], min(seq), max(seq)] if (size, back) == (100, 1) else [seq[5]]:
            opts = alternatives(base, z, ca, parent, step, max(seq), h, size, back, w)
            for km in (5, 10):
                mass, active = summary(opts, z.shape[1], step, w, km)
                a = mass["all"]
                print(
                    factor,
                    size,
                    back,
                    h,
                    km,
                    len(active),
                    f"{a:.2f}",
                    *(
                        f"{100 * q / a:.2f}"
                        for q in (
                            mass["bases"],
                            mass["spread"],
                            mass["points"],
                            mass["shared"],
                            mass["water"],
                            mass["wide"],
                            mass["one"],
                            mass["two"],
                            mass["closure"],
                            mass["sd"],
                            mass["rescued"],
                        )
                    ),
                    mass["cut"],
                    f"{100 * mass['before'] / a:.2f}",
                    f"{100 * mass['after'] / a:.2f}",
                    flush=True,
                )


if __name__ == "__main__":
    print(
        "factor area setback sea walk outlets reached-km2 %multiple-bases %bases-2km %water-points-2km %points-2km-one-outlet %multiple-outlets %outlets-2km %largest-single-loss %largest-two-loss %expected-loss-at-half sd-points %single-gaining-backup-by-10km half-cut %before %after"
    )
    for f in [1, 2]:
        report(Path(sys.argv[1]), sys.argv[2], f)

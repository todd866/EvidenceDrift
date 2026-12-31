"""Straight-on compliant contact scenarios. No clinical force or injury estimates."""

from itertools import product

import numpy as np

from rim import front, scan

# Twice the input energy divided by unit-area stiffness, expressed as
# compression of a 100-area reference patch. CT cells have area 1 x 2.
DEPTH = np.array([0.5, 1.0, 2.0, 4.0, 8.0, 12.0])
BUDGET = 100 * DEPTH**2


def arrest(gaps, area, eye_weight, budget):
    # Positive coordinate means advanced past first eye contact. Sorted
    # gaps are engagement coordinates for independent linear springs.
    pos = np.r_[gaps, 0.0]
    weights = np.r_[np.broadcast_to(area, gaps.shape), eye_weight]
    order = np.argsort(pos)
    pos, weights = pos[order], weights[order]
    k = np.cumsum(weights)
    first = np.cumsum(pos * weights)
    second = np.cumsum(pos**2 * weights)
    at_entry = k * pos**2 - 2 * first * pos + second
    idx = np.searchsorted(np.maximum.accumulate(at_entry), budget, side="right") - 1
    assert min(idx) >= 0
    mean = first[idx] / k[idx]
    t = mean + np.sqrt((budget - second[idx]) / k[idx] + mean**2)
    assert np.all(t >= pos[idx] - 1e-8)
    force = t * k[idx] - first[idx]
    return np.maximum(t, 0.0), force, t


def compare(gaps, shift, area, weight, check=False):
    results = []
    for v in (gaps, gaps - shift):
        # A gap beyond the eye-only compression limit cannot engage.
        v = v[v <= np.sqrt(max(BUDGET) / weight)]
        eye, force, t = arrest(v, area, weight, BUDGET)
        capacity = area * np.minimum(v, 0.0) @ np.minimum(v, 0.0)
        np.testing.assert_array_equal(eye > 1e-8, BUDGET > capacity + 1e-7)
        if check:
            dent = np.maximum(t[:, None] - v, 0.0)
            np.testing.assert_allclose(
                area * (dent**2).sum(axis=1) + weight * eye**2, BUDGET, rtol=1e-8
            )
            np.testing.assert_allclose(
                area * dent.sum(axis=1) + weight * eye, force, rtol=1e-8
            )
        results.append((eye, force, capacity))
    (before, f, c), (after, g, d) = results
    assert min(before - after) > -1e-8 and d >= c - 1e-8
    return before, after, f, g, c, d


def grid(volume):
    for cut in (1300, 1500, 1700):
        x, y, z = front(volume, cut).T
        for side, xc in enumerate((79, 135)):
            shift = (
                4
                * np.clip((21 - abs(x - xc)) / 8, 0, 1)
                * np.clip((10 - abs(z - 73)) / 6, 0, 1)
                * np.clip((73 - y) / 8, 0, 1)
            )
            for u, h, r in product(
                (-8, 0, 8), (-12, -8, -4, 0, 4, 8, 12), (20, 35, 60)
            ):
                dist = (x - xc - u) ** 2 + (z - 92 + h) ** 2
                keep = dist <= r * r
                entry = y[keep] - np.sqrt(r * r - dist[keep])
                patch = shift[keep]
                phase = 2 * (x[keep] % 2) + (z[keep] // 2) % 2
                for apex, eye in product((46, 50, 54), (11, 12, 13)):
                    e = apex + eye - np.sqrt((r + eye) ** 2 - u * u - h * h)
                    yield (cut, side, u, h, r, apex, eye), entry - e, patch, phase


def analysis(volume):
    rows = []
    coarse = []
    softer = []
    for meta, gaps, shift, phase in grid(volume):
        for weight in (25, 100, 400):
            before, after, f, g, c, d = compare(gaps, shift, 2, weight, True)
            rows.append(
                np.column_stack(
                    [
                        np.tile(
                            (*meta, weight, c, d, gaps.min(), (gaps - shift).min()),
                            (len(DEPTH), 1),
                        ),
                        DEPTH,
                        before,
                        after,
                        f,
                        g,
                    ]
                )
            )
        # Change effective support only in the forward-shifted patch.
        # The struck surface and support both contribute to compliance.
        original, original_force, _ = arrest(gaps[gaps <= max(DEPTH)], 2, 100, BUDGET)
        keep = gaps - shift <= max(DEPTH)
        v = (gaps - shift)[keep]
        for ratio in (1.0, 0.75, 0.5, 0.25):
            support = np.where(shift[keep] > 0, 2 * ratio, 2.0)
            overlap, reaction, final = arrest(v, support, 100, BUDGET)
            dent = np.maximum(final[:, None] - v, 0.0)
            np.testing.assert_allclose(
                (dent**2) @ support + 100 * overlap**2, BUDGET, rtol=1e-8
            )
            softer.append((ratio, original, overlap, reaction - original_force))
        for k in range(4):
            keep = phase == k
            a, b, _, _, _, _ = compare(gaps[keep], shift[keep], 8, 100)
            coarse.append((k, (a > 1e-8) & (b <= 1e-8)))
    data = np.vstack(rows)
    assert data.shape == (3402 * 3 * 6, 17)
    cut, side, u, h, r, apex, eye, w, c, d, m, n, depth, a, b, f, g = data.T
    base = w == 100
    crossing = (m >= 0) & (n < 0)
    assert sum(crossing & base) == 107 * 6
    lost = (a > 1e-8) & (b <= 1e-8)
    less = a - b > 1e-8
    higher = g - f > 1e-8
    print(
        "depth weight | baseline contact avoided of which first-order flips | less eye overlap, also higher total reaction | mean overlap before after | force up down"
    )

    def show(mask):
        print(
            *(
                int(sum(mask & v))
                for v in (a > 1e-8, lost, lost & crossing, less, less & higher)
            ),
            *(f"{v[mask].mean():.4f}" for v in (a, b)),
            *(int(sum(mask & v)) for v in (higher, f - g > 1e-8)),
        )

    for k in DEPTH:
        for j in (25, 100, 400):
            print(k, j, end=" ")
            show((depth == k) & (w == j))
    for label, v in (
        ("height", h),
        ("lateral", u),
        ("eye", eye),
        ("probe", r),
        ("side", side),
        ("cut", cut),
        ("apex", apex),
    ):
        for j in np.unique(v):
            print(label, j, end=" ")
            show(base & (depth == 4) & (v == j))
    print(
        "middle weight at depth 4: overlap reductions >0.1, >0.5, >1, >0.5 with >5% greater total reaction"
    )
    mask = base & (depth == 4)
    print(
        *(int(sum(mask & (a - b > v))) for v in (0.1, 0.5, 1.0)),
        int(sum(mask & (a - b > 0.5) & (g > 1.05 * f))),
    )
    print(
        "support ratio, depth | overlap down up, contact avoided added, down with total reaction up"
    )
    for ratio in (1.0, 0.75, 0.5, 0.25):
        old, new, change = np.array([v[1:] for v in softer if v[0] == ratio]).transpose(
            1, 0, 2
        )
        if ratio == 1:
            np.testing.assert_allclose(old.ravel(), a[base], atol=1e-8)
            np.testing.assert_allclose(new.ravel(), b[base], atol=1e-8)
        for k, amount in enumerate(DEPTH):
            down = old - new > 1e-8
            print(
                ratio,
                amount,
                *(
                    int(sum(v[:, k]))
                    for v in (
                        down,
                        new - old > 1e-8,
                        (old > 1e-8) & (new <= 1e-8),
                        (old <= 1e-8) & (new > 1e-8),
                        down & (change > 1e-8),
                    )
                ),
            )
    print("coarse phases, number avoiding contact by depth")
    for j in range(4):
        print(j, *np.sum([x for k, x in coarse if k == j], axis=0))
    print(
        "contact avoided at one or more sampled energies",
        int(sum(lost[base].reshape(-1, len(DEPTH)).any(axis=1))),
    )
    print("positive change in capacity", int(sum(base & (depth == 4) & (d - c > 1e-8))))


if __name__ == "__main__":
    analysis(scan())

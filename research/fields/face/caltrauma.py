"""Reanalyse selected aggregate counts in PMC5087046 Table S1. No burial records."""

from itertools import product

import numpy as np

# Sharp n and rounded %, blunt n and rounded % (placeholder zero when n=0),
# productivity x100, leadership and territorial codes. Rows in published order.
ROWS = np.array(
    [
        [262, 8, 225, 3, 54, 3, 2],
        [11, 9, 11, 0, 48, 3, 1],
        [31, 13, 35, 14, 114, 2, 2],
        [2177, 5, 2239, 4, 80, 2, 2],
        [89, 3, 92, 1, 66, 3, 2],
        [37, 14, 34, 0, 62, 3, 2],
        [127, 6, 122, 5, 61, 6, 2],
        [60, 23, 46, 0, 53, 3, 3],
        [9, 22, 9, 0, 44, 3, 2],
        [60, 7, 65, 0, 48, 3, 1],
        [188, 5, 202, 6, 47, 3, 2],
        [343, 16, 321, 6, 55, 3, 2],
        [7, 0, 7, 29, 66, 3, 2],
        [63, 38, 62, 5, 62, 3, 2],
        [288, 3, 299, 2, 62, 3, 2],
        [139, 27, 130, 2, 48, 3, 1],
        [1, 0, 0, 0, 103, 3, 2],
        [6, 0, 7, 29, 77, 3, 2],
        [41, 5, 41, 12, 59, 3, 2],
    ]
)


def reconstruct(j, total):
    n, p = ROWS[:, j : j + 2].T
    # Inclusive bounds admit either convention at a half percentage point.
    choices = [
        tuple(k for k in range(m + 1) if abs(200 * k - 2 * m * v) <= m)
        for m, v in zip(n, p)
    ]
    assert all(choices)
    counts = np.array(list(product(*choices)))
    restricted = counts[counts.sum(axis=1) == total]
    assert len(restricted)
    print(
        "counts",
        len(counts),
        counts.sum(axis=1).min(),
        counts.sum(axis=1).max(),
        "restricted",
        len(restricted),
    )
    return n, counts, restricted


def slopes(n, counts, weight="burial", adjust=False, drop=()):
    index = np.where((n > 0) & ~np.isin(np.arange(len(n)), drop))[0]
    x = ROWS[index, 4] / 10.0
    cells = ROWS[index, 5] * 10 + ROWS[index, 6] if adjust else np.zeros(len(x))
    if adjust in ("leadership", "territory"):
        cells = ROWS[index, 5 if adjust == "leadership" else 6]
    w = n[index].astype(float) if weight == "burial" else np.ones(len(x))
    if weight == "sqrt":
        w = np.sqrt(n[index])
    z = x.copy()
    for c in set(cells):
        mask = cells == c
        z[mask] -= np.average(x[mask], weights=w[mask])
    factor = w * z / (w @ z**2)
    y = 100 * counts[:, index] / n[index]
    result = y @ factor
    # Independent least squares design for the endpoints and middle row.
    idx = [result.argmin(), len(result) // 2, result.argmax()]
    design = np.column_stack([x, *[cells == c for c in sorted(set(cells))]])
    check = np.linalg.lstsq(
        design * np.sqrt(w[:, None]), (y[idx] * np.sqrt(w)).T, rcond=None
    )[0][0]
    np.testing.assert_allclose(check, result[idx], atol=1e-8)
    return result


def span(v):
    return f"{min(v):.4f} to {max(v):.4f}"


def score(n, counts, adjust):
    # At zero slope, (successes - fitted count) gives the binomial
    # logit score coefficient on each productivity value.
    mask = n > 0
    x = ROWS[mask, 4] / 100.0
    m = n[mask]
    cells = (10 * ROWS[:, 5] + ROWS[:, 6])[mask] if adjust else np.zeros(len(x))
    residual = counts[:, mask].astype(float)
    for c in set(cells):
        ix = cells == c
        residual[:, ix] -= np.outer(residual[:, ix].sum(axis=1) / sum(m[ix]), m[ix])
    np.testing.assert_allclose(residual.sum(axis=1), 0, atol=1e-10)
    cov = residual @ x
    assert np.all(np.sign(cov) == np.sign(slopes(n, counts, adjust=adjust)))
    radius = abs(cov) / abs(residual).sum(axis=1)
    print("minimum max productivity perturbation to zero score", span(radius))
    cuts = np.unique(x)
    tied = np.array([residual[:, x == v].sum(axis=1) for v in cuts])
    tied_radius = abs(cov) / abs(tied).sum(axis=0)
    print(
        "tied perturbation",
        span(tied_radius),
        "within 0.005 separate and tied",
        int(sum(radius < 0.005)),
        int(sum(tied_radius < 0.005)),
    )
    shifted = cuts[:, None] - np.sign(cov) * np.sign(tied) * tied_radius
    np.testing.assert_allclose((shifted * tied).sum(axis=0), 0, atol=1e-8)
    if adjust:
        # The two leadership-2 rows are the only rows in this cell.
        cl = cells == 22
        print(
            "cell 22 share of within productivity spread",
            round(
                float(
                    sum(m[cl] * (x[cl] - np.average(x[cl], weights=m[cl])) ** 2)
                    / sum(
                        sum(
                            m[cells == c]
                            * (
                                x[cells == c]
                                - np.average(x[cells == c], weights=m[cells == c])
                            )
                            ** 2
                        )
                        for c in set(cells)
                    )
                ),
                4,
            ),
        )
    parts = np.array([residual[:, x >= cut].sum(axis=1) for cut in cuts[1:]])
    np.testing.assert_allclose(np.diff(cuts) @ parts, cov, atol=1e-9)
    for label, idx in [
        ("negative", parts.max(axis=1) < -1e-9),
        ("positive", parts.min(axis=1) > 1e-9),
        ("zero", abs(parts).max(axis=1) < 1e-9),
    ]:
        print("cuts", label, *(f"{v:.2f}" for v in cuts[1:][idx]))
    print("equal rank score", span(parts.sum(axis=0)))
    # Ratio of the weight on positive to negative increments needed
    # to cancel the score if all cut increments start equal.
    pos = np.maximum(parts, 0).sum(axis=0)
    neg = -np.minimum(parts, 0).sum(axis=0)
    if min(pos) > 1e-8 and min(neg) > 1e-8:
        print("ratio at zero", span(neg / pos))


def run():
    x = ROWS[:, 4]
    print("political cells; rows distinct productivity sharp n blunt n")
    for a, b in sorted(set(map(tuple, ROWS[:, 5:]))):
        r = ROWS[(ROWS[:, 5] == a) & (ROWS[:, 6] == b)]
        print(a, b, len(r), len(set(r[:, 4])), sum(r[:, 0]), sum(r[:, 2]))
    print(
        "same productivity, different codes",
        sum(
            x[i] == x[j] and tuple(ROWS[i, 5:]) != tuple(ROWS[j, 5:])
            for i in range(len(x))
            for j in range(i)
        ),
    )
    for j, total in ((0, 303), (2, 153)):
        print("sharp" if j == 0 else "blunt")
        n, all_counts, restricted = reconstruct(j, total)
        print(
            "n",
            sum(n),
            "rows",
            sum(n > 0),
            "largest",
            max(n),
            "effective rows",
            round(sum(n) ** 2 / (n @ n), 2),
        )
        mask = ROWS[:, 4] >= 80
        for counts in (all_counts, restricted):
            higher = counts[:, mask].sum(axis=1)
            lower = counts[:, ~mask].sum(axis=1)
            print(
                "cut 0.80 higher and lower",
                sum(n[mask]),
                min(higher),
                max(higher),
                sum(n[~mask]),
                min(lower),
                max(lower),
                "lower minus higher pp",
                span(100 * (lower / sum(n[~mask]) - higher / sum(n[mask]))),
            )
        for key in ("leadership", "territory"):
            print(key, span(slopes(n, restricted, adjust=key)))
        for adj in (False, True):
            print("within politics", adj)
            score(n, restricted, adj)
            for weight in ("burial", "sqrt", "equal"):
                for drop in ([], [int(n.argmax())]):
                    v = slopes(n, all_counts, weight, adj, drop)
                    w = slopes(n, restricted, weight, adj, drop)
                    print(
                        weight,
                        "all" if not drop else "omit largest",
                        span(v),
                        "restricted",
                        span(w),
                    )
            for kind, groups in (
                ("row", [[i] for i in np.where(n > 0)[0]]),
                ("productivity", [np.where(x == k)[0] for k in sorted(set(x[n > 0]))]),
            ):
                values = [slopes(n, restricted, "burial", adj, g) for g in groups]
                print(
                    "omit one",
                    kind,
                    len(groups),
                    "negative",
                    sum(max(v) < 0 for v in values),
                    "positive",
                    sum(min(v) > 0 for v in values),
                    "span",
                    span(np.concatenate(values)),
                )
        for pl, po in [(3, 2), (2, 2)]:
            v = slopes(
                n, restricted, drop=np.where((ROWS[:, 5] != pl) | (ROWS[:, 6] != po))[0]
            )
            print("single cell", pl, po, span(v))


if __name__ == "__main__":
    run()

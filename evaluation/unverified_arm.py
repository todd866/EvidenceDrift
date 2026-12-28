"""Exhaust a missing trial's two event counts, retaining all other rows.

Use only where the two denominators are fixed and valid. Enumeration
weights are not sampling probabilities. The p-values are for sensitivity
to reuse of the chosen rows, not a test of treatment efficacy.
"""

from math import isclose

from .direction import peters_lower
from .endpoint_audit import mh_ratio, validate
from .shared_control import pvalue


def scan(tables, caps, *, alpha=0.10, batch=4096, limit=1000000):
    """One layout of other trials and caps (max events, n, max events, m).

    The Peters slope excludes both uninformative corners. The risk-ratio
    range includes them. Ties in extrema use the first row-major pair.
    """
    import numpy as np

    validate(caps)
    top, n, control, m = caps
    cells = (top + 1) * (control + 1)
    if (
        type(batch) is not int
        or type(limit) is not int
        or not (0 < alpha < 1 and 0 < batch <= limit and cells <= limit)
    ):
        raise ValueError("invalid threshold or grid bound")
    other = list(tables)
    for t in other:
        validate(t)
        if t[0] + t[2] in (0, t[1] + t[3]):
            raise ValueError("other comparisons must be informative")
    if len(other) < 2 or top + control == 0:
        raise ValueError("no informative design")
    low = (2, None)
    high = (-1, None)
    flags = total = 0
    arr = np.array(other, dtype=np.float64)
    den1 = np.append(arr[:, 1], n)
    den2 = np.append(arr[:, 3], m)
    for start in range(0, cells, batch):
        a, b = np.divmod(np.arange(start, min(start + batch, cells)), control + 1)
        ok = (a + b > 0) & (a + b < n + m)
        a, b = a[ok], b[ok]
        if not len(a):
            continue

        def add_col(k, x):
            return np.column_stack(
                (np.broadcast_to(arr[:, k], (len(x), len(other))), x)
            )

        ps, usable = pvalue(add_col(0, a), den1, add_col(2, b), den2)
        if not (usable == len(other) + 1).all():
            raise ValueError("uninformative comparison in regression")
        flags += int((ps < alpha).sum())
        total += len(ps)
        i, j = int(ps.argmin()), int(ps.argmax())
        if ps[i] < low[0]:
            low = float(ps[i]), (int(a[i]), int(b[i]))
        if ps[j] > high[0]:
            high = float(ps[j]), (int(a[j]), int(b[j]))
    for value, (a, b) in (low, high):
        if not isclose(value, peters_lower([*other, (a, n, b, m)]), abs_tol=1e-10):
            raise ValueError("extremum failed scalar verification")
    return {
        "pairs": total,
        "flags": flags,
        "min_p": low[0],
        "min_pair": low[1],
        "max_p": high[0],
        "max_pair": high[1],
        "min_rr": mh_ratio([*other, (0, n, control, m)]),
        "max_rr": mh_ratio([*other, (top, n, 0, m)]),
    }


def unresolved(severe):
    """Vary BOLERO-3 across all 32 severe layouts. Keep the denominators fixed."""
    from .check_glucose import layouts

    if severe[1114][1::2] != (280, 282):
        raise ValueError("unexpected reference sizes")
    out = {}
    for name, caps in (
        ("as_reported_any", (25, 280, 14, 282)),
        ("unrestricted", (280, 280, 282, 282)),
    ):
        rows = []
        for layout in layouts(severe, 1):
            result = scan([v for k, v in layout.items() if k != 1114], caps)
            rows.append(
                {"arcc": layout[1116][::2], "bolero2": layout[1123][::2], **result}
            )
        out[name] = {
            "layouts": len(rows),
            "pairs": sum(r["pairs"] for r in rows),
            "flags": sum(r["flags"] for r in rows),
            "min": min(rows, key=lambda r: r["min_p"]),
            "max": max(rows, key=lambda r: r["max_p"]),
            "rr": [min(r["min_rr"] for r in rows), max(r["max_rr"] for r in rows)],
        }
    return out

"""Independent probability calculation for the arrival assumptions in SahulHuman.
No demographic simulation or external input required. See LANDINGS.md.
"""

import numpy as np
from scipy.special import ndtr


def rounded(lo, hi):
    """Integer outcomes and weights of a rounded continuous uniform."""
    x = np.arange(int(lo), int(hi) + 2)
    p = np.maximum(0, np.minimum(x + 0.5, hi) - np.maximum(x - 0.5, lo)) / (hi - lo)
    return x[p > 0], p[p > 0]


def law(lower=1, upper=775, repair=False):
    # Filter episodes by size without renormalising. Each live index is
    # a remaining budget after the first or a subsequent main draw.
    totals, weights = rounded(650, 775)
    live = np.zeros(776)
    first = np.zeros_like(live)
    for n, w in zip(totals, weights):
        x, p = rounded(25, n / 2)
        first[x] += w * p
        keep = (lower <= x) & (x <= upper)
        live[n - x[keep]] += w * p[keep]
    counts = np.zeros(34)
    final = np.zeros(26)
    # Independent transition matrix for bounded group sizes.
    trans = np.zeros((776, 776))
    for n in range(26, 776):
        x, p = rounded(25, n)
        keep = (lower <= x) & (x <= upper)
        trans[n, n - x[keep]] = p[keep]
    for k in range(2, len(counts) - 1):
        mass = live @ trans
        final += mass[:26]
        counts[k] += mass[0]
        if not repair:
            counts[k] += mass[25]
        stop = 25 if repair else 24
        if lower <= stop:
            counts[k + 1] += sum(mass[lower : min(upper, stop) + 1])
        live = mass
        live[:26] = 0
    assert not live.any()
    return counts, first, final


def duration(counts, mean):
    # Round each normal gap, then add a year as in the schedule.
    # Omit normal tails outside +/- 9 SD. Shift index origin by one.
    x = np.arange(mean // 10, mean * 2 + 1)
    p = ndtr((x + 0.5 - mean) / (0.1 * mean)) - ndtr((x - 0.5 - mean) / (0.1 * mean))
    assert abs(p.sum() - 1) < 1e-14
    gaps = np.zeros(x[-1] + 2)
    gaps[x + 1] = p
    out = np.zeros(len(counts) * len(gaps))
    v = np.ones(1)
    for weight in counts[1:]:
        out[: len(v)] += weight * v
        v = np.convolve(v, gaps)
    assert abs(out.sum() - sum(counts)) < 1e-12
    return out


def direct(n=300000):
    rng = np.random.default_rng(87339)
    total = np.rint(rng.uniform(650, 775, n))
    x = np.rint(rng.uniform(25, total / 2))
    remaining = total - x
    count = np.ones(n, int)
    minimum = x.copy()
    maximum = x.copy()
    while (idx := np.flatnonzero(remaining > 25)).size:
        draw = np.rint(rng.uniform(25, remaining[idx]))
        remaining[idx] -= draw
        count[idx] += 1
        minimum[idx] = np.minimum(minimum[idx], draw)
        maximum[idx] = np.maximum(maximum[idx], draw)
    extra = (remaining > 0) & (remaining < 25)
    count += extra
    spans = []
    for gap in (70, 90):
        waits = np.zeros(n, int)
        for k in range(1, count.max()):
            idx = np.flatnonzero(count > k)
            waits[idx] += 1 + np.rint(rng.normal(gap, gap / 10, len(idx))).astype(int)
        spans.extend([waits.mean(), (waits >= 700).mean()])
    return np.array(
        [
            count.mean(),
            extra.mean(),
            (remaining == 25).mean(),
            ((minimum >= 65) & ~extra).mean(),
            (maximum <= 155).mean(),
            *spans,
        ]
    )


def main():
    c, first, f = law()
    np.testing.assert_allclose([c.sum(), first.sum(), f.sum()], 1)
    print("random series | census equivalents assume one male per female")
    print("mean first census", round(2 * first @ np.arange(len(first)), 5))
    print("first below 130", round(first[:65].sum(), 7))
    print("last remainder 0, 1..24, 25", *np.round([f[0], sum(f[1:25]), f[25]], 7))
    print("mean census admitted", round(1425 - 50 * f[25], 5))
    print(
        "count probabilities 2 to 10, 11+", *np.round(c[2:11], 7), round(sum(c[11:]), 7)
    )
    all_large = law(lower=65)[0].sum()
    small_max = law(upper=155)[0].sum()
    stats = np.array([c @ np.arange(len(c)), sum(f[1:25]), f[25], all_large, small_max])
    print("mean count, small last, omitted 25, all >=130, all <=310", *stats.round(7))
    raw = direct()
    print("direct check", *raw.round(7))
    np.testing.assert_allclose(raw[:5], stats, rtol=0, atol=0.006)
    print(
        "among >=90% retained, all >=130 upper, some >310 lower",
        round(all_large / 0.9, 6),
        round(1 - small_max / 0.9, 6),
    )
    for repair in [False, True]:
        counts = law(repair=repair)[0]
        for mean in (70, 90):
            v = duration(counts, mean)
            if not repair:
                j = 5 if mean == 70 else 7
                assert abs(v @ np.arange(len(v)) - raw[j]) < 1.2
                assert abs(v[700:].sum() - raw[j + 1]) < 0.001
                print(
                    "among >=90% retained, span >=700 upper",
                    round(v[700:].sum() / 0.9, 7),
                )
            print(
                "include 25",
                repair,
                "interval",
                mean,
                "mean span, q05 median q95, P(700..900), P(>=700)",
                round(v @ np.arange(len(v)), 3),
                *np.searchsorted(v.cumsum(), [0.05, 0.5, 0.95]),
                round(v[700:901].sum(), 7),
                round(v[700:].sum(), 7),
            )
    for i in [70, 90, 110, 120]:
        times = [0] + list(range(i, 10 * i + 1, i + 1))
        print(
            "regular interval",
            i,
            "events",
            len(times),
            "span",
            times[-1],
            "exact ten at equal spacing",
            9 * i,
        )


if __name__ == "__main__":
    main()

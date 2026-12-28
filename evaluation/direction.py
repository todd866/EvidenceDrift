"""Check one-sided p-values under a symmetric, continuous null distribution.

The two-sided p-value must be twice the smaller tail. The statistic must
be signed, centred at zero under the null, and oriented as specified in
the hypothesis. This check cannot infer which direction was prespecified.
"""

from math import atan, fsum, isfinite, log, pi, sqrt


def _peters_fit(tables):
    """Weighted log odds ratio on reciprocal total N with an intercept.

    Inputs are (events, N, control events, control N) on the same outcome.
    Reject uninformative or impossible tables. Use raw counts in the weight
    and a 0.5 correction in the log odds ratio if any cell is zero.
    """
    points = []
    for a, n, b, m in tables:
        if not all(type(v) is int for v in (a, n, b, m)):
            raise ValueError("expected integer counts")
        if min(n, m) <= 0 or not (0 <= a <= n and 0 <= b <= m):
            raise ValueError("invalid event count or denominator")
        if a + b in (0, n + m):
            raise ValueError("no information on the odds ratio")
        offset = 0.5 if min(a, n - a, b, m - b) == 0 else 0
        odds = (a + offset) * (m - b + offset) / ((n - a + offset) * (b + offset))
        weight = (a + b) * (n + m - a - b) / (n + m)
        points.append((weight, 1 / (n + m), log(odds)))
    if len({x for _, x, _ in points}) < 2:
        raise ValueError("need distinct total sample sizes")
    total = fsum(w for w, _, _ in points)
    mean_x = fsum(w * x for w, x, _ in points) / total
    mean_y = fsum(w * y for w, _, y in points) / total
    xx = fsum(w * (x - mean_x) ** 2 for w, x, _ in points)
    xy = fsum(w * (x - mean_x) * (y - mean_y) for w, x, y in points)
    slope = xy / xx
    rss = fsum(w * (y - mean_y - slope * (x - mean_x)) ** 2 for w, x, y in points)
    return slope, xx, rss, len(points) - 2


def peters_slope(tables):
    """Slope of log odds ratio against reciprocal total sample size."""
    return _peters_fit(tables)[0]


def peters_lower(tables):
    """Left-tail Student probability for the Peters regression.

    The reference model assumes independent effects. Computing a value for
    dependent rows only reproduces what a row-level test would report.
    """
    slope, xx, rss, df = _peters_fit(tables)
    if df < 1 or rss <= 0:
        raise ValueError("no residual variance estimate")
    # Substitute t = sqrt(df) tan(theta) in the reference density.
    # Integrate cos(theta) ** (df-1) by reduction, also at pi/2.
    z = slope * sqrt(xx / rss)
    c = 1 / sqrt(1 + z * z)
    s = z * c
    a, b, start = (s, 1, 3) if df % 2 == 0 else (atan(z), pi / 2, 2)
    for k in range(start, df, 2):
        a = (s * c ** (k - 1) + (k - 1) * a) / k
        b *= (k - 1) / k
    return min(1.0, max(0.0, 0.5 + 0.5 * a / b))


def directional_p(statistic, two_sided, alternative):
    if alternative not in ("less", "greater"):
        raise ValueError("specify less or greater before examining the results")
    if not isfinite(statistic) or not 0 <= two_sided <= 1:
        raise ValueError("expected a finite statistic and a probability")
    if statistic == 0 and two_sided != 1:
        raise ValueError("zero statistic needs an exact two-sided p of one")
    favours = statistic < 0 if alternative == "less" else statistic > 0
    return two_sided / 2 if favours else 1 - two_sided / 2


def compare(statistic, two_sided, reported, alternative, *, alpha, tolerance=1e-6):
    """Return the expected tail and both decisions. Use unrounded inputs."""
    if not 0 < alpha < 1 or not 0 <= reported <= 1 or not 0 <= tolerance < 0.5:
        raise ValueError("invalid threshold, probability or tolerance")
    expected = directional_p(statistic, two_sided, alternative)
    matches = abs(expected - reported) <= tolerance
    opposite = abs(1 - expected - reported) <= tolerance
    label = (
        "ambiguous"
        if matches and opposite
        else "matches"
        if matches
        else "opposite"
        if opposite
        else "neither"
    )
    return {
        "expected": expected,
        "tail": label,
        "reported_below": reported < alpha,
        "expected_below": expected < alpha,
        "near_cutoff": min(abs(alpha - expected), abs(alpha - reported)) <= tolerance,
    }

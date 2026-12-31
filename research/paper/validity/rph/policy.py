"""Decision changes compatible with published margins. No individual records."""

from dataclasses import dataclass
from math import comb, erfc, exp, log, sqrt

from cohorts import difference


@dataclass(frozen=True)
class Replay:
    """One stratum, two decisions. Lower bounds on the two overlap cells."""

    n: int
    observed: int
    rule: int
    both_min: int = 0
    rule_only_min: int = 0

    def switches(self):
        """All feasible (observed only, rule only) given these constraints alone."""
        low = max(0, self.both_min, self.observed + self.rule - self.n)
        high = min(self.observed, self.rule - self.rule_only_min)
        if min(vars(self).values()) < 0 or low > high or max(self.observed, self.rule) > self.n:
            raise ValueError("inconsistent counts")
        for both in range(high, low - 1, -1):
            yield self.observed - both, self.rule - both


def minimum_changes(groups):
    """Disjoint exhaustive strata only. Ignores any further joint restrictions."""
    return tuple(map(sum, zip(*(next(g.switches()) for g in groups))))


# PMC10971025 sections 3.1–3.5 and Tables 4–7. Within the composite,
# ICU admission is distinct from the >24 h ICU criterion for inclusion.
OTHER = Replay(3754 - 764, 974 - 490, 983 - 437)
ICU = Replay(460, 384, 316)
NON_ICU = Replay(764 - 460, 490 - 384, 437 - 316)
COMPOSITE = Replay(764, 490, 437)
HIGH_RISK = Replay(764, 490, 437, 309, 48)
SURGERY = Replay(140, 122, 110)


def hits():
    """PMID 42726697 abstract. Conditional on replay being a fixed-label subset."""
    actual = 2154 - 1598
    proposed = 811 - 317
    size = 811 + 39016
    recipients = proposed + 934
    omitted = actual + 919 - recipients
    if not 0 <= omitted <= 41737 - size:
        raise ValueError("cannot be a nested cohort")
    return {
        "observed_capture": (actual, actual + 919),
        "replay_capture": (proposed, recipients),
        "replay_volume": (811, size),
        "excluded": (omitted, 41737 - size),
        "net_losses": (max(0, actual - omitted) - proposed,
                       min(actual, recipients) - proposed),
    }


def paired_p(loss, gain):
    """Two-sided exact McNemar test for a hypothetical complete pairing."""
    n = loss + gain
    return min(1., sum(comb(n, i) for i in range(min(loss, gain) + 1)) * 2 / (2**n))


def comparison(a, n, b, m):
    """Unadjusted post vs pre odds ratio and two-sided Pearson p without correction."""
    z = abs(a*m - b*n) * sqrt((n+m) / (n*m*(a+b)*(n+m-a-b)))
    return b*(n-a) / (a*(m-b)), erfc(z / sqrt(2))


# PMC9532293 Table 3, including alternate period denominators.
NORWAY = {
    "over_called": (562, 665, 366, 436),
    "over_registry": (562, 721, 366, 513),
    "under_severe": (18, 122, 31, 102),
    "under_registry": (18, 721, 31, 513),
    "correct": (141, 721, 116, 513),
}


def scan_splits():
    """Wollongong Tables 2–3. Conditional inversion of a rounded, crude Wald OR."""
    for before in range(1, 103):
        for after in range(1, 161):
            odds = after * (103-before) / ((161-after)*before)
            if round(odds, 2) != .61:
                continue
            delta = 1.95996398454 * sqrt(sum(
                1/x for x in (after, 161-after, before, 103-before)
            ))
            limits = tuple(round(exp(log(odds) + d), 2) for d in (-delta, delta))
            if limits == (.26, 1.42):
                yield before, after


def outcomes():
    # Wollongong Table 1. Differences after minus before in percentage points.
    return {
        "surgical_review": difference(65, 166, 64, 105),
        "missed_injury": difference(2, 166, 2, 105),
        "unplanned_return": difference(6, 162, 6, 101),
        "return_missing_extremes": (100 * (6/166 - 10/105), 100 * (10/166 - 6/105)),
    }


if __name__ == "__main__":
    for partition in [(COMPOSITE, OTHER), (ICU, NON_ICU, OTHER), (HIGH_RISK, OTHER)]:
        print("minimum switches (off, on)", minimum_changes(partition))
    print("US", hits())
    print("paired p examples", paired_p(25, 10), paired_p(50, 35))
    for label, row in NORWAY.items():
        print(label, comparison(*row))
    print("AU", outcomes(), "compatible scan pairs", list(scan_splits()))

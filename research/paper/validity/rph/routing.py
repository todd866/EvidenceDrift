"""Information retained by two binary rule summaries, at fixed destination volume.

Cells are marginal counts. Nothing here predicts which patient benefits from transport.
See discretion.md for definitions, sources and imputation caveats.
"""

from dataclasses import dataclass
from fractions import Fraction as F
from math import log2


@dataclass(frozen=True)
class Split:
    """Counts ordered by (severe to I, other to I, severe elsewhere, other elsewhere)."""
    yes: int
    other: int
    missed: int
    rest: int

    def __post_init__(self):
        if min(self.values()) < 0:
            raise ValueError("negative count")

    def values(self):
        return self.yes, self.other, self.missed, self.rest

    @property
    def severe(self):
        return self.yes + self.missed

    @property
    def size(self):
        return sum(self.values())

    @property
    def volume(self):
        return self.yes + self.other

    def minus(self, y):
        return Split(*(a-b for a, b in zip(self.values(), y.values())))

    def cell(self):
        return self.severe, self.size - self.severe

    def information(self):
        """I(severity; destination) in bits in this empirical stratum."""
        if not self.size:
            return 0.
        return sum(
            k/self.size * log2(k*self.size/(n*m))
            for k, n, m in [
                (self.yes, self.severe, self.volume),
                (self.other, self.size-self.severe, self.volume),
                (self.missed, self.severe, self.size-self.volume),
                (self.rest, self.size-self.severe, self.size-self.volume),
            ] if k
        )


def from_margins(n, severe, volume, captured):
    return Split(captured, volume-captured, severe-captured, n-severe-volume+captured)


def rounded_count(n, tenths):
    hits = [k for k in range(n+1) if (2*tenths-1)*n <= 2000*k < (2*tenths+1)*n]
    if len(hits) != 1:
        raise ValueError("rounded rate does not identify an integer")
    return hits[0]


# PMC7026224 Tables 1 and 2, adult strata. Total severe transported from
# Results, interpreting rates as rounded proportions of the tabulated counts.
# B's Brabant severe count sums the cells 27+6+3. Printed percentages suggest
# a second stress case with 35. The origin of the discrepancy is unknown.
CENTRAL = (
    from_margins(4950, 435, 1724, rounded_count(435, 784)),
    from_margins(357+54+82, 155+1+2, 357, 155),
    from_margins(503+179+257, 126+6+6, 503, 126),
)
BRABANT = (
    from_margins(6859, 165, 1882, rounded_count(165, 727)),
    from_margins(213+249+48, 53+5+1, 213, 53),
    from_margins(174+346+61, 27+6+3, 174, 27),
)


def best_expected(cells, slots):
    """Cells are (severe, other). Allocate first to highest empirical risk.

    Conditional on the cell, all members have equal selection probability.
    Exchange one lower for a higher expected yield until no improvement exists.
    """
    if slots < 0 or any(min(row) < 0 for row in cells):
        raise ValueError("infeasible input")
    result = F(0)
    for rate, n in sorted(((F(a, a+b), a+b) for a, b in cells if a+b), reverse=True):
        take = min(n, slots)
        result += take * rate
        slots -= take
    if slots:
        raise ValueError("capacity above population")
    return result


def overlap_intervals(total, a, b):
    """Feasible numbers positive on both labels, in each outcome by destination cell."""
    total.minus(a)
    total.minus(b)
    return [(max(0, x+y-t), min(x, y))
            for t, x, y in zip(total.values(), a.values(), b.values())]


def worst_neither(total, a, b):
    """Choose overlaps to minimise the severe odds ratio in the unflagged remainder."""
    bounds = overlap_intervals(total, a, b)
    # Lower bounds for severe at I and other elsewhere, upper for the reverse.
    v = [n-x-y+interval[edge] for n, x, y, interval, edge in
         zip(total.values(), a.values(), b.values(), bounds, (0, 1, 1, 0))]
    return Split(*v)


def capacities(total, a, b):
    """Maximise expected yield over every joint table compatible with the margins.

    Each interval is contiguous. Sums over destination therefore give contiguous
    independent ranges for the severe and other overlaps. Only these sums affect yield.
    """
    iy, io, my, mo = overlap_intervals(total, a, b)
    for s in range(iy[0]+my[0], iy[1]+my[1]+1):
        for z in range(io[0]+mo[0], io[1]+mo[1]+1):
            cells = [
                (s, z),
                (a.severe-s, a.size-a.severe-z),
                (b.severe-s, b.size-b.severe-z),
                (total.severe-a.severe-b.severe+s,
                 total.size-total.severe-a.size+a.severe-b.size+b.severe+z),
            ]
            yield best_expected(cells, total.volume), s, z


def summary(total, a, b):
    remainder = total.minus(a)
    neither = worst_neither(total, a, b)
    bound, s, z = max(capacities(total, a, b))
    return {
        "observed": total.yes,
        "outside_A": remainder.values(),
        "best_A": float(best_expected([a.cell(), remainder.cell()], total.volume)),
        "best_AB": float(bound),
        "maximising_overlap": (s, z),
        "at_worst_neither": neither.values(),
        "min_OR_neither": float(F(neither.yes*neither.rest, neither.other*neither.missed)),
        "bits_per_arrival_given_A": sum(r.size*r.information() for r in (a, remainder))/total.size,
    }


if __name__ == "__main__":
    for region in (CENTRAL, BRABANT, (*BRABANT[:2], from_margins(581, 35, 174, 27))):
        print(summary(*region))

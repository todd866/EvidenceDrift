"""Arithmetic checks for the PATCH-Trauma ordinal follow-up.

Only published aggregate margins are used here.  The coupling helpers are
identification calculations: they show which pairings of two marginal score
distributions remain possible, not what any participant actually experienced.
"""

from dataclasses import dataclass
from math import gcd
from operator import gt, lt, eq


TXA_6M = (123, 0, 90, 52, 148, 87, 49, 23)
PLACEBO_6M = (144, 2, 67, 47, 144, 80, 44, 31)
TXA_6M_N = 657
PLACEBO_6M_N = 643

# Victoria Fig 2. Each time is a separate cross-section of the same study arms.
VICTORIAN_6M = (58, 0, 40, 26, 69, 45, 18, 12)
VICTORIAN_24M = (61, 0, 20, 13, 47, 36, 34, 50)


@dataclass(frozen=True)
class Coupling:
    """An integer transport table and its common denominator."""

    matrix: tuple[tuple[int, ...], ...]
    denominator: int

    @property
    def mass(self):
        return sum(map(sum, self.matrix))


def _scale(a, b):
    """Put two empirical distributions over one exact integer denominator."""
    if len(a) != len(b) or min(a+b) < 0 or not sum(a)*sum(b):
        raise ValueError("invalid distributions")
    na, nb = sum(a), sum(b)
    common = na * nb // gcd(na, nb)
    return tuple(x * (common // na) for x in a), tuple(x * (common // nb) for x in b), common


def _max_flow(left, right, allowed):
    """Small capacitated bipartite max-flow, returning a witness matrix."""
    n, m = len(left), len(right)
    graph = [[] for _ in range(n + m + 2)]
    source, sink = n + m, n + m + 1

    def edge(u, v, cap):
        graph[u].append([v, cap, len(graph[v])])
        graph[v].append([u, 0, len(graph[u]) - 1])

    for i, cap in enumerate(left):
        edge(source, i, cap)
    for j, cap in enumerate(right):
        edge(n + j, sink, cap)
    for i, row in enumerate(allowed):
        for j, ok in enumerate(row):
            if ok:
                edge(i, n + j, min(left[i], right[j]))

    flow = 0
    while True:
        parent = [None] * len(graph)
        queue = [source]
        for u in queue:
            for k, (v, cap, rev) in enumerate(graph[u]):
                if cap and parent[v] is None and v != source:
                    parent[v] = (u, k)
                    queue.append(v)
        if parent[sink] is None:
            break
        add = sum(left)
        v = sink
        while v != source:
            u, k = parent[v]
            add = min(add, graph[u][k][1])
            v = u
        v = sink
        while v != source:
            u, k = parent[v]
            e = graph[u][k]
            e[1] -= add
            graph[v][e[2]][1] += add
            v = u
        flow += add

    matrix = [[0] * m for _ in range(n)]
    for i in range(n):
        for v, cap, rev in graph[i]:
            if n <= v < n + m:
                # Reverse residual capacity is the used amount.
                matrix[i][v - n] = graph[v][rev][1]
    return flow, tuple(tuple(row) for row in matrix)


def _complete(left, right, partial):
    """Complete a partial transport table by matching residual rows with residual columns."""
    row_left = [a - sum(row) for a, row in zip(left, partial)]
    col_left = [b - sum(partial[i][j] for i in range(len(left))) for j, b in enumerate(right)]
    if min(row_left + col_left) < 0 or sum(row_left) != sum(col_left):
        raise ValueError("infeasible partial coupling")
    out = [list(row) for row in partial]
    for i, need in enumerate(row_left):
        for j, available in enumerate(col_left):
            take = min(need, available)
            out[i][j] += take
            need -= take
            col_left[j] -= take
            if not need:
                break
        if need:
            raise ValueError("partial coupling cannot be completed")
    return tuple(tuple(row) for row in out)


def ordinal_bounds(treatment=TXA_6M, control=PLACEBO_6M, relation=gt):
    """Min/max probability numerator and witness for any binary relation.

    Maximise flow over favourable edges, then fill residual margins. Residual
    positive nodes cannot share a favourable edge, else flow was not maximal.
    For the minimum, run the same algorithm with the *union* of all other edges.
    """
    left, right, den = _scale(treatment, control)

    def witness(maximise):
        allowed = [[relation(i+1, j+1) == maximise for j in range(len(right))]
                   for i in range(len(left))]
        mass, partial = _max_flow(left, right, allowed)
        return (mass if maximise else den-mass), Coupling(_complete(left, right, partial), den)

    return witness(False), witness(True)


def survival_witness(scores):
    """Feasible PATCH coupling. Death on TXA implies death on placebo.

    Restrict survivors who would have died on placebo to the given scores. Feasibility of opposite extremes proves the sharp [0,1]
    range in both the restricted and unrestricted classes. Survivor disability
    may worsen. Monotone ordinal scores would contradict the score-8 margin.
    """
    a, b, den = _scale(TXA_6M, PLACEBO_6M)
    allowed = [[(i == j if i == 0 else (j != 0 or (i+1) in scores))
                for j in range(8)] for i in range(8)]
    mass, matrix = _max_flow(a, b, allowed)
    if mass != den or b[0] <= a[0]:
        raise ValueError("no such full witness with positive rescued mass")
    return Coupling(matrix, den)


def threshold_bounds(scores, total_n):
    """Min/max per threshold under arbitrary outcomes for missing scores.

    All observed deaths are recorded in score 1. At threshold 2, the
    additional information on vital status can be used separately.
    """
    missing = total_n - sum(scores)
    if missing < 0 or total_n <= 0:
        raise ValueError("invalid total")
    return [(1., 1.)] + [
        (sum(scores[t:])/total_n, (sum(scores[t:])+missing)/total_n)
        for t in range(1, len(scores))
    ]


def crossing(before, after, total, cut=7):
    """Sharp minimum observed below-to-at-least-cut transitions."""
    if max(sum(before), sum(after)) > total or total < 0:
        raise ValueError("invalid cohort size")
    return max(0, sum(after[cut-1:]) - sum(before[cut-1:]) - (total-sum(before)))


VICTORIA = (
    (VICTORIAN_6M, VICTORIAN_24M, 297),
    ((66, 2, 31, 21, 69, 44, 16, 15), (71, 0, 18, 17, 27, 41, 37, 44), 287),
)

if __name__ == "__main__":
    for op in (gt, lt, eq):
        print(op.__name__, [round(n/c.denominator*100, 3) for n, c in ordinal_bounds(relation=op)])
    for tx, co in zip(threshold_bounds(TXA_6M, 657), threshold_bounds(PLACEBO_6M, 643)):
        print("RD envelope, pp", round(100*(tx[0]-co[1]), 2), round(100*(tx[1]-co[0]), 2))
    print("Good recovery crossings", [crossing(*v) for v in VICTORIA])



# Main report Fig 3, ordered by time from injury. One and two missing times.
DELAY = ((87,172,74,150), (153,267,152,288), (66,132,72,119))


def heterogeneity():
    """Risk difference heterogeneity, approximate inverse variance Q with 2 df."""
    from math import exp
    terms = []
    for x,n,y,m in DELAY:
        p, q = x/n, y/m
        terms.append((p-q, 1/(p*(1-p)/n + q*(1-q)/m)))
    mean = sum(d*w for d,w in terms) / sum(w for d,w in terms)
    q = sum(w*(d-mean)**2 for d,w in terms)
    return q, exp(-q/2)

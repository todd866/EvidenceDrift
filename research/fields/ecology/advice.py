"""Aggregate fishing nominations and synthetic stress tests. See ADVICE.md."""

from fractions import Fraction
from hashlib import sha256
from math import comb
from subprocess import check_output
import networkx as nx
import pymupdf

URL = "https://www2.psych.ubc.ca/~henrich/pdfs/henrich%26broesch%20esm.pdf"


def source():
    raw = check_output(["curl", "-fsSL", "--retry", "2", "--max-time", "120", URL])
    assert (
        sha256(raw).hexdigest()
        == "c267377ec6fe318a779a78648c522e96c472a0f9963fc09dffc21b0c920d1bed"
    )
    with pymupdf.open(stream=raw, filetype="pdf") as doc:
        page = " ".join(doc[10].get_text().split())
    row = page.split("Table 1A.")[-1].split("Fishing ", 1)[1].split(" Yams", 1)[0]
    assert row == "67 2.075 4.556 21 29.11%"


def matches(n, total, squares, den):
    # SD rounded to the nearest thousandth.
    v = n * squares - total * total
    return 9111**2 * n * den <= 2000**2 * v < 9113**2 * n * den


def support(n, total, squares, peak):
    # One peak reserved. Bit q means sum of squares q is attainable.
    if peak > total or squares < peak * peak:
        return []
    t = total - peak
    q = squares - peak**2
    mask = (1 << (q + 1)) - 1
    bits = [1] + [0] * t
    sizes = []
    for count in range(1, n + 1):
        if bits[t] >> q & 1:
            sizes.append(count)
        nxt = [0] * (t + 1)
        for i, b in enumerate(bits):
            if b:
                for d in range(1, min(peak, t - i) + 1):
                    nxt[i + d] |= (b << (d * d)) & mask
        bits = nxt
    return sizes


# A constructed indegree profile. No actual network edges or labels.
IN = [21, 20, 19, 18, 7, 3] + [2] * 22 + [1] * 7 + [0] * 32
OUT = [2] * 20 + [1] * 21 + [3] * 26


def construct(single):
    # The leading adviser (index zero) is named by 'single' one-option
    # learners, and by 21-single three-option learners.
    fixed = set(range(20, 20 + single)) | set(range(41, 62 - single))
    net = nx.DiGraph()
    for i, k in enumerate(OUT):
        net.add_edge("start", i, capacity=k - int(i in fixed))
        for j, c in enumerate(IN):
            if j and c and i != j:
                net.add_edge(i, 67 + j, capacity=1)
    for j, c in enumerate(IN):
        if j:
            net.add_edge(67 + j, "end", capacity=c)
    value, flow = nx.maximum_flow(net, "start", "end")
    assert value == 118
    g = [
        {v - 67 for v, f in flow[i].items() if f} | ({0} if i in fixed else set())
        for i in range(67)
    ]
    assert [len(a) for a in g] == OUT and all(i not in a for i, a in enumerate(g))
    assert [sum(j in a for a in g) for j in range(67)] == IN
    return g


def cut(g, absent):
    return sum(bool(a) and a <= absent for i, a in enumerate(g) if i not in absent)


def risk(g, k, leader):
    # Uniform k absent, optionally conditional on 0 among them.
    n = len(g)

    def prob(required):
        a = len(required)
        return Fraction(
            comb(n - a - 1, k - a) if a <= k else 0,
            comb(n - int(leader), k - int(leader)),
        )

    return sum(
        prob(a | ({0} if leader else set()))
        for i, a in enumerate(g)
        if a and (not leader or i != 0)
    )


def main():
    source()
    n = 67
    ts = [t for t in range(n * 5 + 1) if 4149 * n <= 2000 * t < 4151 * n]
    assert ts == [139]
    for den in (n - 1, n):
        qs = [q for q in range(139, 139 * 21 + 1, 2) if matches(n, 139, q, den)]
        print("SD denominator", den, "squared sums", qs)
    assert len(IN) == len(OUT) == 67 and sum(IN) == sum(OUT) == 139
    assert sum(x * x for x in IN) == 1679 and max(IN) == 21
    print("centralization percent", round(100 * (67 * 21 - 139) / 66**2, 4))
    sizes = support(67, 139, 1679, 21)
    print("possible positive counts from moments", sizes)
    gs = [construct(i) for i in range(22)]
    losses = [cut(g, {0}) for g in gs]
    assert losses == list(range(22))
    print("loss when leader away", losses)
    print(
        "absent | uniform | includes top, zero sole users | includes top, 21 sole users"
    )
    for k in (1, 3, 7, 14, 21, 34):
        a, b = gs[0], gs[-1]
        assert all(risk(a, k, False) == risk(g, k, False) for g in gs)
        print(
            k,
            *(
                round(float(x), 5)
                for x in [risk(a, k, False), risk(a, k, True), risk(b, k, True)]
            ),
        )


if __name__ == "__main__":
    main()

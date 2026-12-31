"""Audit printed rows of Figures 2–6. From root use PYTHONPATH=toolkit."""

import json
import sys

from evaluation.response_projection import envelope, observed
from oncology_replay import F2, F6, W2, W6, fit

# Labels ambiguous across two references each use two placeholder keys per pair.
refs = {
    2: [14, 15, 16, 19, 32, 34, 35, 36, 40, 41, 42, 43, 44],
    3: [12, 13, 21, "H1", 23, 24, 25, 26, 27, 28, "H2", 30],
    4: [11, "W1", 31, 38, 45],
    5: ["W2", 20, 33, 37, 39, 46],
    6: [
        11,
        12,
        13,
        14,
        15,
        16,
        "W1",
        19,
        20,
        21,
        "H1",
        23,
        24,
        25,
        26,
        27,
        28,
        30,
        31,
        32,
        34,
        35,
        36,
        37,
        38,
        39,
        40,
        42,
        43,
        44,
        45,
        46,
    ],
}
data = {
    2: F2,
    3: [
        [18, 119],
        [18, 119],
        [15, 100],
        [42, 210],
        [14, 95],
        [24, 156],
        [30, 180],
        [44, 220],
        [48, 240],
        [13, 85],
        [46, 230],
        [23, 150],
    ],
    4: [[5, 59], [12, 60], [24, 120], [33, 150], [98, 567]],
    5: [[14, 72], [22, 78], [28, 140], [30, 120], [38, 191], [155, 735]],
    6: F6,
}
weights = {
    2: W2,
    3: [6.3, 6.3, 5.3, 11, 5, 8.2, 9.5, 11.5, 12.6, 4.5, 12.1, 7.9],
    4: [11, 11.2, 18.5, 21.2, 38.1],
    5: [5.4, 5.9, 10.5, 9, 14.3, 54.9],
    6: W6,
}
# Publication-specific cohort sizes. Each record is (PubMed ID, size).
cohorts = {
    11: (32479189, 59),
    12: (33219460, 256),
    13: (33808781, 123),
    14: (36265101, 151),
    15: (35338369, 92),
    16: (29884413, 361),
    19: (31422216, 361),
    20: (41202504, 15),
    21: (31460818, 100),
    23: (35155226, 137),
    24: (32758163, 46),
    25: (37879241, 59),
    26: (40491285, 290),
    27: (41716388, 105),
    28: (36039457, 32),
    30: (38440229, 77),
    31: (39105897, 21),
    32: (40262400, 882),
    36: (30383184, 267),
    37: (38457288, 48),
    39: (21377930, 286),
    43: (36219809, 882),
    44: (36473143, 947),
    45: (33794205, 697),
    46: (32294530, 736),
}


def main():
    first = {}
    for f, n, q, i2 in [
        (2, 5930, 61.58, 80.5),
        (3, 1904, 6.59, 0),
        (4, 956, 6.52, 38.7),
        (5, 1336, 3.54, 0),
        (6, 8880, 92.37, 66.4),
    ]:
        fitrow = fit(data[f])
        assert (fitrow["n"], fitrow["Q"], fitrow["I2"], fitrow["weights"]) == (
            n,
            q,
            i2,
            weights[f],
        )
        for pos, (k, pair) in enumerate(zip(refs[f], data[f], strict=True), 1):
            if f == 6:
                assert first[k][2] == pair
            else:
                assert k not in first
                first[k] = (f, pos, pair)
    assert len(first) == 36 and len(set(refs[6])) == 32
    print("omitted", [(k, v) for k, v in first.items() if k not in refs[6]])
    if len(sys.argv) > 1:
        with open(sys.argv[1]) as src:
            manifest = json.load(src)
        for k, (p, _) in cohorts.items():
            assert int(manifest[str(k)]["article"]["id"]) == p
        print(
            "different Table 1 N",
            [
                k
                for k, (_, _, (_, n)) in first.items()
                if isinstance(k, int)
                and (v := manifest[str(k)]["cells"][4]).isdigit()
                and int(v) != n
            ],
        )
    excess = {
        k: (first[k], p, m) for k, (p, m) in cohorts.items() if first[k][2][1] > m
    }
    print("excess", len(excess), len(cohorts), excess)
    print("event excess", [k for k, ((_, _, (x, _)), _, m) in excess.items() if x > m])
    print(
        "F6 displayed weight",
        sum(w for k, w in zip(refs[6], W6, strict=True) if k in excess),
    )
    print(
        "F3 nearest integer to 15 or 20 percent",
        sum(min(abs(100 * x - r * n) for r in (15, 20)) <= 50 for x, n in data[3]),
    )
    for f, rows in data.items():
        reduced = fit(
            [pair for k, pair in zip(refs[f], rows, strict=True) if k not in excess]
        )
        print(f, "remove excess", reduced["n"], reduced["p"], reduced["I2"])
    a, b = (281, 102, 126), (278, 101, 110)
    print(envelope(a, b), observed(a, b, 55, 42))


if __name__ == "__main__":
    main()

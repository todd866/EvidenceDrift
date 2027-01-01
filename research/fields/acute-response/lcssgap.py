"""LCSS registry audit. Python standard library. Prints aggregate results."""

from hashlib import sha256
import json
from math import sqrt
import re
from statistics import mean
from urllib.request import urlopen

query = 'AREA[ConditionSearch]Cancer AND (AREA[OutcomeSearch]"best improvement" OR AREA[OutcomeSearch]"maximum improvement" OR AREA[OutcomeSearch]"best change from baseline")'
records = [
    (
        "NCT00102804",
        7,
        1,
        "937e412c177d56fd12f7340f3595d5cd88097f452d8e83b9847ec7f8697adef7",
    ),
    (
        "NCT01168973",
        5,
        -1,
        "110a2d47bc298336052ae9b3065e1e11960d04e2a475ddd856a76d8c14c54fb3",
    ),
    (
        "NCT01703091",
        6,
        -1,
        "875d8594043a726c2ce24f228b0a04d11c5bfdeba764f0ff32c2b2af36c59275",
    ),
]


def half_unit(s):
    return 0.5 * 10 ** (-len(s.partition(".")[2]))


def parse(c, arm):
    n = int(re.search(r"n=(\d+), *(\d+)", c["title"])[arm + 1])
    m = c["categories"][0]["measurements"][arm]
    assert m["groupId"] == f"OG00{arm}"
    v = m["value"]
    s = m["spread"]
    return n, sign * float(v), half_unit(v), float(s) + half_unit(s)


for key, index, sign, digest in records:
    data = json.load(
        urlopen("https://clinicaltrials.gov/api/v2/studies/" + key, timeout=40)
    )
    x = data["resultsSection"]["outcomeMeasuresModule"]["outcomeMeasures"][index - 1]
    if sha256(json.dumps(x, sort_keys=True).encode()).hexdigest() != digest:
        raise ValueError(key + " registry outcome changed")
    assert x["paramType"] == "MEAN" and x["dispersionType"] == "Standard Deviation"
    for arm in range(2):
        rows = [parse(c, arm) for c in x["classes"]]
        for count, idx in [(6, 9), (9, 10)]:
            m, joint, r, _ = rows[idx]
            bounds = []
            for n, y, e, sd in rows[:count]:
                assert n >= m
                # Group mean of m out of n. Use population divisor n
                # for a conservative bound with either SD convention.
                by_range = (n * (y - e) - (n - m) * 100) / m
                by_sd = y - e - sd * sqrt((n - m) / m)
                bounds.append(max(by_range, by_sd))
            separate = mean(row[1] for row in rows[:count])
            print(
                key,
                arm,
                count,
                m,
                *(
                    round(v, 5)
                    for v in (
                        separate,
                        joint,
                        separate - joint,
                        mean(bounds) - joint - r,
                    )
                ),
            )

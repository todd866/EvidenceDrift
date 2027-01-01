"""Reweight reported peaks in Song et al. (2015), tables 2 and 3."""

from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
import sys
import xml.etree.ElementTree as ET

PIN = "7cca840d2420f21b7efe74c2bd1724c20f71a56301083e3265c3c245a46b5dfa"
SITES = ("Frontal", "Zygoma", "Maxilla")


def read(path):
    data = Path(path).read_bytes()
    assert sha256(data).hexdigest() == PIN
    tables = ET.fromstring(data).findall(".//table-wrap")
    out = {}
    for kind, table in zip(("stress", "strain"), tables[1:], strict=True):
        for row in table.findall(".//tr"):
            r = ["".join(i.itertext()).strip().replace("−", "-") for i in row]
            if r[0] in SITES:
                site = r.pop(0)
            if r[0] in ("MWOS", "MWS"):
                out[kind, site, r[0]] = r[1:]
    return out


def interval(text, mode):
    x = F(text)
    if mode == "printed":
        return x, x
    digits = len(text.split(".")[1])
    if mode == "two":
        digits = max(digits, 2)
    radius = F(1, 2 * 10**digits)
    return x - radius, x + radius


def diff(x, y, metric):
    if metric == "relative":
        return y / x - 1
    if metric == "squared":
        return y * y - x * x
    assert metric == "raw"
    return y - x


def changes(data, element, metric="raw", mode="printed"):
    result = []
    for site in SITES:
        a, b = interval(data["strain", site, "MWOS"][element], mode)
        c, d = interval(data["strain", site, "MWS"][element], mode)
        result.append((diff(b, c, metric), diff(a, d, metric)))
    return result


def cutoff(bounds):
    # For any remaining allocation the worst case is a pure endpoint.
    forehead, cheek, jaw = (hi for _, hi in bounds)
    worst = max(cheek, jaw)
    assert forehead < 0 < worst
    return worst / (worst - forehead)


def main(path):
    data = read(path)
    for site in SITES:
        for i in (0, 1):
            x, y = (F(data["strain", site, m][i]) for m in ("MWOS", "MWS"))
            print(
                site,
                "AB"[i],
                "delta",
                y - x,
                "percent of absent, present",
                "%.3f %.3f" % (100 * (y - x) / x, 100 * (y - x) / y),
            )
    for i in (1, 2, 3):
        x, y = (abs(F(data["stress", "Frontal", m][i])) for m in ("MWOS", "MWS"))
        print(
            ("", "A negative", "B positive", "B negative")[i],
            "MPa magnitude delta",
            y - x,
        )
    print("minimum forehead fraction for nonincrease in each weighted summary")
    for mode in ("printed", "two", "literal"):
        for metric in ("raw", "relative", "squared"):
            limits = [cutoff(changes(data, i, metric, mode)) for i in (0, 1)]
            print(mode, metric, *limits, "joint %.5f" % max(limits))

    print("A + 2B change ranges, then forehead fraction for nonincrease")
    for mode in ("printed", "two", "literal"):
        z = balance(data, mode)
        print(
            mode, *(f"[{l},{h}]" for l, h in z), cutoff(z) if mode != "printed" else 0
        )


def balance(data, mode):
    a, b = [changes(data, i, mode=mode) for i in (0, 1)]
    return [(u + 2 * s, v + 2 * t) for (u, v), (s, t) in zip(a, b)]


if __name__ == "__main__":
    main(sys.argv[1])

"""Chronological sensitivity at Ga-Mohana Hill, ages in thousands of years."""

from hashlib import sha256
from math import sqrt
from subprocess import check_output, CalledProcessError
import xml.etree.ElementTree as ET
import numpy as np
from scipy.integrate import quad
from scipy.special import ndtr

PUBLISHER = "https://journals.plos.org/plosone/article/file?id=10.1371/journal.pone.0270104&type=manuscript"
URL = "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC9299332/fullTextXML"
PIN = "a8bbb5dc39b6a6882d50c0140630c5098406abaf7b7547e1e1af4eacb93bb388"
# OSL central ages and 1 sigma from the occupation study, DOI 10.1038/s41586-021-03419-0
OSL = [(105.2, 3.3), (30.9, 1.8), (14.8, 0.8)]


def ages():
    cmd = ["curl", "-fsSL", "--retry", "2", "--max-time", "60"]
    try:
        raw = check_output(cmd + [PUBLISHER])
    except CalledProcessError:
        raw = check_output(cmd + [URL])
    doc = ET.fromstring(raw)
    table = doc.find(".//table-wrap")
    rows = [
        [" ".join("".join(e.itertext()).split()) for e in r]
        for r in table.findall(".//tr")
    ]
    data = [(r[0], *r[-3:-1]) for r in rows[1:]]
    assert sha256(repr(data).encode()).hexdigest() == PIN and rows[0][-2] == "2σ"
    return [(k, float(m), float(s) / 2) for k, m, s in data]


def union(intervals):
    out = []
    for a, b in sorted(intervals):
        if out and a <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], b))
        else:
            out.append((a, b))
    return out


def witnesses(intervals):
    pts = []
    for a, b in sorted(intervals, key=lambda t: t[1]):
        if not pts or a > pts[-1]:
            pts.append(b)
    return pts


def match(osl, data, delta):
    # Independent Gaussian date perturbations, conditioning on the common
    # occupation draw. The same occupation must be used for all 33 samples.
    mu, sd = osl
    means = np.array([m for _, m, s in data])
    errors = np.array([s for _, m, s in data])

    def f(z):
        t = mu + sd * z
        q = ndtr((t + delta - means) / errors) - ndtr((t - delta - means) / errors)
        return (1 - np.prod(1 - q)) * np.exp(-z * z / 2) / np.sqrt(2 * np.pi)

    return quad(f, -10, 10, epsabs=1e-10, points=np.arange(-9, 10))[0]


def run(data):
    old = [v for v in data if v[1] > 90]
    assert len(data) == 33 and len(old) == 5
    for mult in (1, 2):
        intervals = [(m - mult * s, m + mult * s) for _, m, s in old]
        print(
            mult,
            "sigma union",
            [(round(a, 3), round(b, 3)) for a, b in union(intervals)],
        )
        print(
            "fewest point dates",
            len(witnesses(intervals)),
            [round(v, 3) for v in witnesses(intervals)],
        )
    print("occupation, retained, within 0.5 / 1 / 2 / 5 ka")
    for date in OSL:
        for keep in ["all", "18–16", "18–17"] if date == OSL[0] else ["all"]:
            sub = [v for v in data if keep == "all" or v[0].startswith(keep)]
            print(
                date[0],
                keep,
                len(sub),
                *(f"{match(date, sub, d):.5f}" for d in (0.5, 1, 2, 5)),
            )
    print(
        "mass in nominal old window",
        f"{ndtr((114 - 105.2) / 3.3) - ndtr((100 - 105.2) / 3.3):.5f}",
    )
    # Shared date errors within sample labels, independent standard normal per prefix.
    rng = np.random.default_rng(1052)
    for rho in (0.0, 0.5, 1.0):
        n = 400000
        occ = rng.normal(*OSL[0], n)
        nearest = np.full(n, np.inf)
        for prefix in ("18–16", "18–17"):
            shared = rng.standard_normal(n)
            for k, m, s in old:
                if k.startswith(prefix):
                    t = m + s * (
                        sqrt(rho) * shared + sqrt(1 - rho) * rng.standard_normal(n)
                    )
                    nearest = np.minimum(nearest, abs(occ - t))
        print(
            "correlation",
            rho,
            *(f"{np.mean(nearest <= d):.4f}" for d in (0.5, 1, 2, 5)),
        )
        if rho == 0:
            assert all(
                abs(np.mean(nearest <= d) - match(OSL[0], old, d)) < 0.004
                for d in (0.5, 1, 2, 5)
            )


if __name__ == "__main__":
    run(ages())

"""CODIACS-QoL aggregate sensitivity analysis. Optional arguments: design and economics XML."""
import hashlib
import sys
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

from scipy.optimize import brentq
from scipy.stats import f, ncf


def source(i, accession, digest):
    url = f"https://pmc-oa-opendata.s3.amazonaws.com/{accession}/{accession}.xml"
    raw = Path(sys.argv[i]).read_bytes() if len(sys.argv) > 1 else urllib.request.urlopen(url, timeout=45).read()
    if hashlib.sha256(raw).hexdigest() != digest:
        raise ValueError(f"review changed source {accession}")
    return ET.fromstring(raw)


def flat(node):
    return " ".join("".join(node.itertext()).split())


design = source(1, "PMC6754099.1", "d769731701b60e16ede54808ca8dcfac12ce09495437ea76868b6cc3e07ddd46")
econ = source(2, "PMC10784112.1", "3d3a3dfdf0a6b16ab3c98cf2a38c42b98a1384af4652eb4763d44ac10e00116b")
assert "0.21 * 0.2 + 0.055 * 0.8 = 0.086" in flat(design)
assert "0.031/0.17" in flat(design)
# Manual transcription from primary report, Results, doi linked in CODIACS.md.
usual, notify, enhanced = 500, 501, 499
screened, positive, agreed = 494, 38, 28
assert agreed == 4 + 14 + 10
print("positivity", positive / screened, "agreement per assignment", agreed / enhanced)


def power(gap, a=usual, b=notify, c=enhanced, sd=0.17):
    # Equal means in first two arms. Weighted between-arm SS / common variance.
    df = a + b + c - 3
    nc = c * (a + b) / (a + b + c) * (gap / sd) ** 2
    return ncf.sf(f.isf(.05, 2, df), 2, df, nc)


print("design check", power(.18 * .17, 475, 475, 475))
for reach in [.20, positive / enhanced, agreed / enhanced]:
    gap = .155 * reach
    print("reach, gap, omnibus power", reach, gap, power(gap))
print("80% gap", brentq(lambda d: power(d) - .80, .001, .1))

abstract, body = flat(econ.find(".//abstract")), flat(econ.find(".//body"))
assert "+0.003 QALY in Screen and Notify" in abstract and "+0.004 QALYs in Screen, Notify, and Treat" in abstract
assert "Screen and Notify was 0.004 QALYs" in body and "Screen, Notify, and Treat was 0.003 QALYs" in body
table = next(flat(t) for t in econ.iter("table-wrap") if "7440" in flat(t))
assert all(str(k) in table for k in (7440, 6204, 6745, "−839", "−352", "−45"))
dn, dt = 6204 - 7440, 6745 - 7440
assert dn == -839 - 352 - 45
print("outside mental health", (-839 - 352) / dn)
for section, qn, qt in [("abstract", .003, .004), ("results", .004, .003)]:
    n, t = 100000 * qn - dn, 100000 * qt - dt
    print(section, "net benefits N, T, T minus N", n, t, t - n)
    assert n > t > 0

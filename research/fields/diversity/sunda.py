"""Recompute regional pressure proxies from Supplementary Table 1D only."""
import hashlib
import subprocess
from fractions import Fraction as Q
import pymupdf

URL = "https://pmc-oa-opendata.s3.amazonaws.com/PMC9899273.1/42003_2023_4510_MOESM1_ESM.pdf"
SHA = "3da2f8342d5b3dd03965ad1116f729dd470f1191d4ff4cbe8cfe44c786f573d0"


def read():
    raw = subprocess.check_output(["curl", "-fsSL", "--retry", "2", URL])
    if hashlib.sha256(raw).hexdigest() != SHA:
        raise ValueError("Check supplement version")
    with pymupdf.open(stream=raw, filetype="pdf") as doc:
        words = doc[33].get_text().split() + doc[34].get_text().split()[1:]
    words = words[words.index("26"):]
    rows = {}
    for j in range(0, len(words), 7):
        t, a, n, d, b, m, e = [Q(w.replace(",", "")) for w in words[j:j+7]]
        # Allow half a unit on printed Ne and half a last place on the density.
        if max(abs(n-a*d)-a/2000, abs(m-b*e)-b/2000) > Q(1, 2) or t in rows:
            raise ValueError(t, float(n/a-d),float(m/b-e))
        rows[t] = ((a, n), (b, m))
    if list(rows) != [*range(26, 21, -1), *(Q(i, 2) for i in range(42,-1,-1))]:
        raise ValueError("unexpected ages")
    return rows


def factors(old, new):
    area, ne = old
    end, later = new
    return 100*(1-end/area), area/end, later/ne, (later*area)/(ne*end)


def displaced(retained, weight, arrival):
    # Old density = 1 on retained land and weight on lost land.
    movers = (1-retained)*weight*arrival
    return movers/(retained+movers)


def transmission(x, family, outside, steps):
    """One family teacher and one random outside teacher, independent draws."""
    for _ in range(steps):
        x = 1 - (1-family*x)*(1-outside*x)
    return x


def show(xs):
    return " ".join(f"{float(x):.4f}" for x in xs)


if __name__ == "__main__":
    r = read()
    print(len(r), "ages checked in both regions")
    print("ka_start ka_end region %lost inverse_area Ne_ratio proxy_ratio")
    for start, stop in [(20,11),(20,10),(26,6.5),(20,6.5),(12,9),(12,8),(6.5,6)]:
        for i, label in enumerate(["island","mainland"]):
            print(start, stop, label, show(factors(r[start][i], r[stop][i])))
    print("ka island/mainland proxy ratio")
    for t in (20, 12, 11, 10.5, 10, 9, 8, 6.5):
        (a,n),(b,m) = r[t]
        print(t, show([n*b/(a*m)]))
    print("20 to 11 ka island scenario: old density multiplier, newcomer share at 25%,100% arrival")
    kept = r[11][0][0]/r[20][0][0]
    for w in [Q(1,4), 1, 4]:
        print(float(w), show(displaced(kept,w,p) for p in (Q(1,4),1)))
    print("family outside initial after_10_generations")
    start = float(displaced(kept,1,1))
    for f, h in [(0.8,0), (0.8,0.2), (0.8,0.6)]:
        print(f, h, show([start, transmission(start,f,h,10)]))

"""Aggregate age-depth checks. Reference: 10.1073/pnas.2020042118, S1E and Table 2."""
import hashlib
import io
import subprocess
from fractions import Fraction as Q

import openpyxl
import pymupdf

BASE = "https://authors.library.caltech.edu/api/records/5htnq-q9f09/files/"
SHEET = "pnas.2020042118.sd01.xlsx"
PAPER = "e2020042118.full.pdf"
SHA = {
    SHEET: "92abef3280343c4026e0a82d09fd7751b735b39a5d12cd4595e0966ef6bf165d",
    PAPER: "01422c4348522e20b79f976eddff5a101134e5353405dd053e08021efc562604",
}
PROBS = tuple(map(Q, ("0.025", "0.1", "0.5", "0.9", "0.975")))


def fetch(name):
    raw = subprocess.check_output(["curl", "-fsSL", "--retry", "2", "--max-time",
                                   "90", BASE + name + "/content"])
    assert hashlib.sha256(raw).hexdigest() == SHA[name]
    return raw


def inputs():
    with pymupdf.open(stream=fetch(PAPER), filetype="pdf") as doc:
        words = doc[5].get_text("words")
        line = [w[4] for w in sorted(words) if 695 < w[1] < 697]
        assert line[0] == "KRM" and line[-5:] == ["∼101", "to", "66", "65", "0.3"]
        assert line[3:5] == ["(20", "m)"]
    book = openpyxl.load_workbook(io.BytesIO(fetch(SHEET)), read_only=True, data_only=True)
    data = list(book["Dataset S1E"].values)
    assert tuple(Q(str(v)) for v in data[2][5:10]) == PROBS
    ages = {}
    for row in data[3:]:
        ages[row[0]] = (str(row[1]).strip(), Q(str(row[2])),
                        dict(zip(PROBS, map(lambda x: Q(str(x)), row[5:10]))))
    assert list(ages) == list(range(0,381,5))
    assert [ages[x][0] for x in (0,20,25,150,155,275,280,380)] == [
        "topsoil","topsoil","1","end 5","6","12","13","13"]
    for a,b in zip(list(ages.values()), list(ages.values())[1:]):
        assert a[1] < b[1] and all(a[2][p] <= b[2][p] for p in PROBS)
    return ages


def span(ages, top, base):
    assert top < base
    _, t, tq = ages[top]
    _, b, bq = ages[base]
    years = b-t
    scale = 10*(base-top)  # centimetres to metres, years to millennia
    outer = bq[PROBS[-1]] - tq[PROBS[0]]
    return years, scale/years, outer, scale/outer


def coverage(ages, top, base, rate):
    # For B-T < limit it suffices to have B <= b and T >= t with b-t < limit.
    limit = Q(10*(base-top))/rate
    duration = span(ages,top,base)[0]
    markov = max(Q(0), 1-duration/limit)
    quantile = max([Q(0)]+[p-q for p,b in ages[base][2].items()
                           for q,t in ages[top][2].items() if b-t < limit])
    return limit, markov, quantile


def fmt(values):
    return " ".join(f"{float(x):.4f}" for x in values)


def run(ages):
    print("depths cm, mean span y, rate m/ka, outer span y, outer rate m/ka")
    for a,b in [(0,380),(25,380),(25,275),(150,275),(155,275),(155,280),(150,280),
                (150,170),(170,200),(200,210),(210,230),(230,245),(245,275),(280,380)]:
        print(a,b,fmt(span(ages,a,b)))
    print("KRM thickness 20 m, printed and endpoint durations, rates")
    for duration in (65,101-66):
        print(duration,fmt([Q(20,duration)]))
    print("threshold m/ka, critical span y, lower bounds from mean and quantiles")
    for top,base in [(150,275),(155,275),(150,280),(155,280)]:
        for threshold in (Q(12,100), Q(3,10), Q(20,65), Q(20,35), Q(1)):
            print(top,base,fmt([threshold,*coverage(ages,top,base,threshold)]))
    print("fixed 20 cm windows wholly in 155-275, min and max rates")
    rates = [(span(ages,x,x+20)[1],x) for x in range(155,256,5)]
    for rate,x in (min(rates),max(rates)):
        print(x,x+20,fmt([rate]))


if __name__ == "__main__":
    run(inputs())

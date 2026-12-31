"""Public aggregate Klasies River checks. See KRMPREY.md for conditions."""
from fractions import Fraction as Q
import hashlib
import html
import re
import subprocess

BASE = "https://link.springer.com/article/10.1007/s12520-026-02470-0"
FIG = "https://media.springernature.com/lw685/springer-static/image/art%3A10.1007%2Fs12520-026-02470-0/MediaObjects/12520_2026_2470_Fig5_HTML.png"
# Manual labels from Figure 5 in phase order. Cut, percussion, tooth, etching.
MARKS = [(110,191,53,10), (234,277,160,18), (55,73,128,20),
         (60,108,95,22), (59,178,44,31)]


def fetch(url):
    return subprocess.check_output(["curl", "-fsSL", "--retry", "2", "--max-time", "75", url])


def table(n):
    raw = fetch(f"{BASE}/tables/{n}").decode()
    tab, = re.findall(r"<table\b.*?</table>", raw, re.S)
    return [[" ".join(html.unescape(re.sub("<[^>]*>", "", cell)).split())
             for cell in re.findall(r"<t[dh]\b.*?</t[dh]>", row, re.S)]
            for row in re.findall(r"<tr\b.*?</tr>", tab, re.S)]


def number(s):
    return int(s.split()[0].replace(",", ""))


def chisq(a, n, b, m):
    return Q((a*m-b*n)**2*(n+m), n*m*(a+b)*(n+m-a-b))


def bounds(a, total, used):
    assert 0 <= a <= used <= total
    return Q(a,total), Q(a+total-used,total)


def switch(low, n, high, m):
    # Smallest extra positive count in the first group to exceed the second.
    return max(0, high*n//m + 1-low)


def possible(count, lo, hi, total):
    return [n for n in range(1,total+1) if lo*n <= 100*count <= hi*n]


def run():
    assert hashlib.sha256(fetch(FIG)).hexdigest() == "bf881b85282bcc0091dd3a32b10b043c4b37d27a7ee0b3c33bf52604c456ca46"
    t, u = table(2), table(8)
    assert hashlib.sha256(repr(t).encode()).hexdigest() == "3cbba5cc7e4a05cf0ce5b42dae2d69f69a238124be147e74ad477163ed5562a6"
    assert hashlib.sha256(repr(u).encode()).hexdigest() == "3959dbb4bd4a1d4ce28164608b05bb1ec4898a1681a29f86a0f102c29a6e1169"
    assert t[1][:5] == ["(ml)", "(g)", "m3", "N", "(kg/m3)"]
    assert u[0][1:] == ["Cut Marks","Percussion Marks","Tooth Marks","Gastric Acid Etching"]
    totals = []
    ml, grams = [], []
    print("layer m3_from_ml listed_m3 density_from_ml listed_density")
    for idx, name in zip([2,5,8,11,14,17], ["SBLS","BOSTHREE","BOS1+2","SMONE","HHH","Total"]):
        r = t[idx]
        start = 1 if idx in (8,11) else 3
        v, mass, reported, count, density, small, used = r[start:start+7]
        assert number(small)+number(used) == number(count)
        ml.append(number(v))
        grams.append(number(mass))
        totals.append(number(used))
        assert int(100*Q(grams[-1], ml[-1])) == Q(reported)*100
        assert abs(grams[-1]/1000/float(reported)-float(density)) < .011
        print(name, f"{ml[-1]/1e6:.6f}", reported, f"{grams[-1]*1000/ml[-1]:.2f}", density)
    for values in (ml, grams, totals):
        assert sum(values[:-1]) == values[-1]
    groups = [(0,), (1,2,3), (4,)]
    sample = [sum(totals[i] for i in g) for g in groups]
    n = [number(u[j][1]) for j in (2,4,6)]
    assert sum(n) == number(u[-1][1])
    print("phase analysed denominator marked printed_pct computed_pct lower_pct upper_pct")
    for j, g in enumerate(groups):
        counts = [sum(MARKS[i][k] for i in g) for k in range(4)]
        assert counts == list(map(number, u[3+2*j][2:]))
        for k in range(4):
            assert sum(map(number, u[2+2*j][2+3*k:5+3*k])) == counts[k]
        a = counts[2]
        print(j, sample[j], n[j], a, u[3+2*j][4].split()[1],
              *(f"{100*float(p):.3f}" for p in (Q(a,n[j]),*bounds(a,sample[j],n[j]))))
    assert list(map(sum,zip(*MARKS))) == list(map(number,u[-1][2:]))
    print("pooled tooth", u[-1][4], f"{48000/sum(n):.3f}")
    for k,i,j in [(2,0,1),(1,0,1),(0,1,2),(0,0,1)]:
        a,b = [number(u[3+2*r][2+k]) for r in (i,j)]
        print("Pearson",k,i,j,f"{float(chisq(a,n[i],b,n[j])):.3f}")
    print("extra needed vs minimum middle", *(switch(MARKS[i][2],totals[i],383,sample[1]) for i in (0,4)))
    gap = sample[1]-n[1]
    for i in groups[1]:
        a, tmax = MARKS[i][2], totals[i]
        print("tooth range scored", i, f"{100*a/tmax:.3f}", f"{100*a/(tmax-gap):.3f}")
    for k,lo,hi in [(0,15,16),(1,20,21)]:
        possible_n = possible(MARKS[1][k],lo,hi,2000)
        print("BOSTHREE denominator", k, min(possible_n), max(possible_n))


if __name__ == "__main__":
    run()

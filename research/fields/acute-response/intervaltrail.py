"""Screen a PDF with pdftotext -raw. A flag prompts inspection, never auto-repair."""
from collections import Counter
from hashlib import sha256
from pathlib import Path
import re
import subprocess
import sys

PIN = 'c256527065f7d4472d998e51ee24dd0c3edbcb8c6949faf9f2ee52229c444a7e'
NUM = r'[-+]?\s*\d+[.,]\d+'
LABEL = r'95\s*%\s*(?:CI|KI|CrI)'
PATTERN = re.compile(
    rf'(?<![\d.,])({NUM})\s*[,;(\[]*\s*{LABEL}\s*[:=,\[(]*\s*'
    rf'({NUM})\s*(?:to|bis|;|,|–|-)\s*({NUM})(?!\d)', re.I)


def extract(page):
    for match in PATTERN.finditer(page.replace('−', '-').replace('–', '-')):
        yield tuple(float(''.join(v.split()).replace(',', '.')) for v in match.groups())


def screen(pdf):
    raw = subprocess.check_output(['pdftotext', '-raw', pdf, '-']).decode()
    pages = raw.rstrip('\f').split('\f')
    seen = 0
    flags = Counter()
    for page, data in enumerate(pages, 1):
        for x, lo, hi in extract(data):
            seen += 1
            if not lo <= x <= hi:
                flags[page] += 1
                print(page, x, lo, hi, 'reversed' if lo > hi else 'outside')
    print(len(pages), 'pages', seen, 'matches', sum(flags.values()), 'flags')
    if sha256(Path(pdf).read_bytes()).hexdigest() == PIN:
        assert len(pages) == 311 and seen == 350
        assert flags == {31:1, 38:1, 58:1, 162:5, 188:1}


if __name__ == '__main__':
    assert list(extract('−0,10 (95% KI −0,20; 0,03)')) == [(-.1,-.2,.03)]
    assert list(extract('0.22 (95% CI 0.11–0.33)')) == [(.22,.11,.33)]
    assert list(extract('-1.2, 95% CI -\n2.1 to -0.3')) == [(-1.2,-2.1,-.3)]
    screen(sys.argv[1])


def figure_three():
    """Briggs Fig 3, two rounded tabular SMDs and normal 95% limits."""
    from math import erfc, sqrt
    a, b = -.357, -.083
    va = ((-.015 - (-.699))/3.92)**2
    vb = ((.302 - (-.467))/3.92)**2
    q = (a-b)**2/(va+vb)
    tau2 = max(0, ((a-b)**2-va-vb)/2)
    u, v = 1/(va+tau2), 1/(vb+tau2)
    mean = (a*u+b*v)/(u+v)
    se = sqrt(1/(u+v))
    print('Fig 3 SMD, limits, two-sided p, Q p',mean,mean-1.96*se,mean+1.96*se,
          erfc(abs(mean/se)/sqrt(2)),erfc(sqrt(q/2)))
    assert abs(mean+.235)<.002 and .08<erfc(abs(mean/se)/sqrt(2))<.09


if __name__ == '__main__':
    figure_three()

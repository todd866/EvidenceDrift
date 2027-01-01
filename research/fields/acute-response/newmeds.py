"""Audit three local public PDFs in order: journal article, DS1, German supplement.
Requires Poppler. Text extraction cannot certify the visible glyphs.
"""
from hashlib import sha256
from pathlib import Path
from subprocess import check_output
import re
import sys

def extract(file, digest, page):
    assert sha256(Path(file).read_bytes()).hexdigest() == digest
    return check_output(['pdftotext','-f',str(page),'-l',str(page),'-layout',file,'-']).decode()

article, supplement, german = sys.argv[1:]
a = extract(article,'13b4b5865a7417b1033f245a17e3f1cb960a46d2c2d880b189e92cd40a10e456',1)
t = extract(article,'13b4b5865a7417b1033f245a17e3f1cb960a46d2c2d880b189e92cd40a10e456',2)
s = extract(supplement,'43c58e8282dcbf81587e8519280968c9aa7590b44ca8b640eb523bc7bd7ad21d',1)
g = extract(german,'c256527065f7d4472d998e51ee24dd0c3edbcb8c6949faf9f2ee52229c444a7e',38)
counts = [tuple(map(int,p)) for p in re.findall(r'n=(\d+); Placebo: n=(\d+)',s)]
assert len(counts)==34
assert re.search(r'F1J-MC-HMATB.*n=264; Placebo: n=89',s)
assert 86+91+87==264
batches = [tuple(map(sum,zip(*counts[i:j]))) for i,j in [(0,4),(4,11),(11,23),(23,34)]]
assert batches==[(1021,524),(1509,781),(2455,888),(2425,1134)]
active, placebo = map(sum,zip(*counts))
assert active+placebo==10737 and '10 737' in a
rows = list(map(int,re.findall(r'(?:Placebo|Active)\s+\(n = (\d+)\)',t)))
assert rows==[3258,7323,1328,3046,1102,2345,828,1932]
assert rows[:2]==[sum(rows[2::2]),sum(rows[3::2])]
bands=[sum(rows[i:i+2]) for i in (2,4,6)]
assert all(f'(n={n})' in g for n in bands)
print('DS1, Table 1, gap by arm (active, placebo)',active+placebo,sum(bands),active-rows[1],placebo-rows[0])
assert 'Medium (22–25)' in t and 'HAMD 23-25' in g and 'HAMD <22' in g
assert '70.035 to 0.125' in g
print('article text layer gives 70.035', '70.035' in a)
print('German interval contains estimate',70.035 <= .045 <= .125)
print('corrected interval contains zero',-.035 <= 0 <= .125)

"""Two PMC XML files followed by three PMC table images, in manifest order."""
import hashlib
import itertools
from pathlib import Path
import sys
from xml.etree import ElementTree as ET

files = {
    'lev4047314.xml':'0814800b2d36c00fb291cc024909a1ad8c5752fefd72f141f7f631262e071277',
    'lev4411644.xml':'ba4fda809d723872c0d7da3e9026d4f7d92670463e5c03c2fed62729c5f026a1',
    'yic-29-197-g003.jpg':'296b7686898ecfc07b45ace2637b8fa1378ea8c80dfbe0fbf88ed3d0f49b1dcd',
    'yic-29-197-g006.jpg':'e61be11aecb87f1ca285c2771890f07df06f0930a77afe8696f7ae237613f83a',
    'yic-29-197-g007.jpg':'87400a19fd54089deb06ae3dc00a3ba27643729e87d721838b8e2d63dbd31a45',
}
root = Path(sys.argv[1])
for f,h in files.items():
    if hashlib.sha256((root/f).read_bytes()).hexdigest() != h:
        raise ValueError(f)
fun, sym = [ET.parse(root/f) for f in list(files)[:2]]
refs = list(sym.iter('ref'))[24:29]
for author,ref in zip(['Asnis','Bakish','Gommoll','Sambunaris','Montgomery'],refs,strict=True):
    assert author in ''.join(ref.itertext()) and author in ''.join(fun.getroot().itertext())
s = ' '.join(''.join(sym.getroot().itertext()).split())
assert '2598 patients (placebo, n = 1032; levomilnacipran ER, n = 1566)' in s
assert '27.7% versus 21.5%' in s and '44.7% versus 34.5%' in s
assert 'unemployed' in ''.join(fun.getroot().itertext())

def compatible(n, tenths):
    return [i for i in range(n+1) if 2*abs(1000*i-n*tenths) <= n]

# Manual overall-row transcriptions from Tables 1, 2 and 3. Active then placebo.
full = (1566,1032)
base = (1308,887)
missing = tuple(a-b for a,b in zip(full,base))
assert missing == (258,145)
for label, symptoms, function, both in [
    ('remission',(277,215),(267,200),(217,151)),
    ('response',(447,345),(469,361),(385,287))]:
    possibilities = []
    for i in range(2):
        triples = list(itertools.product(compatible(full[i], symptoms[i]),
                                         compatible(base[i], function[i]),
                                         compatible(base[i], both[i])))
        assert triples and all(j <= min(sy,fn) and sy+fn-j <= full[i] for sy,fn,j in triples)
        possibilities.append(triples)
    print(label,possibilities)
    gaps, thresholds = [], []
    for (s1,f1,j1),(s0,f0,j0) in itertools.product(*possibilities):
        for d in range(min(missing[0],s1-j1)+1):
            for p in range(min(missing[1],s0-j0)+1):
                diff = (j1+d)*full[1] - (j0+p)*full[0]
                gaps.append(100*diff/(full[0]*full[1]))
                if diff <= 0:
                    thresholds.append((100*(p/missing[1]-d/missing[0]),d,p))
    print('bounds pp', min(gaps),max(gaps),'smallest excluded rate disadvantage pp, drug, placebo',min(thresholds))

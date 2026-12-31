"""Compare locked readings with cached, unchanged Gemini calls."""
import csv, hashlib, json, subprocess, sys
from pathlib import Path
from collections import Counter
from math import sqrt

def report(counts):
    n = sum(counts.values())
    classes = sorted({x for pair in counts for x in pair})
    hit = sum(counts[x,x] for x in classes)
    expected = sum(sum(counts[x,y] for y in classes) *
                   sum(counts[y,x] for y in classes) for x in classes)/n**2
    p, z = hit/n, 1.96
    mid = (p+z*z/(2*n))/(1+z*z/n)
    half = z*sqrt((p*(1-p)+z*z/(4*n))/n)/(1+z*z/n)
    print('second/Gemini',*classes)
    for x in classes:
        print(x,*[counts[x,y] for y in classes])
    k = (p-expected)/(1-expected) if expected < 1 else float('nan')
    print(f'{hit}/{n} agreement, Wilson {mid-half:.3f} to {mid+half:.3f}, kappa {k:.3f}')

if __name__ == '__main__':
    rows = list(csv.DictReader(open('reader_labels.tsv'),delimiter='\t'))
    raw = subprocess.check_output([sys.executable,'reader_sample.py'])
    pairs = Counter()
    for r,line in zip(rows,raw.splitlines(keepends=True),strict=True):
        i,k,p,*_ = json.loads(line)
        assert [str(i),k,p] == [r['index'],r['trial'],r['pmid']]
        assert hashlib.sha256(line).hexdigest() == r['sha256']
        file = Path('endpoint',k+'-'+p)
        if not file.exists():
            print('missing',i)
            continue
        a,b = r['second'],json.loads(file.read_bytes())['category']
        pairs[a,b] += 1
        if a != b:
            print(i,a,b)
    if pairs:
        report(pairs)
        binary = Counter()
        for (a,b),n in pairs.items():
            binary[a=='exact',b=='exact'] += n
        report(binary)

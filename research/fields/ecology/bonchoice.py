"""Reassign the hinderer role in every alternate history of experiment 3."""
from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
from math import comb
from pathlib import Path
import sys
import pymupdf

PIN = "c948670e229c01776c18c237cc532b08bc6cd21f454043eea9f8ccdf39b0fda2"


def read(path):
    if sha256(Path(path).read_bytes()).hexdigest() != PIN:
        raise ValueError('Supplement changed')
    results = []
    with pymupdf.open(path) as doc:
        for i, (start, width, n) in enumerate([
                ('(Downward)', 5, 24), ('Hinderer Choice', 4, 22),
                ('Difference Score', 6, 18), ('control)', 5, 24)], 1):
            values = ' '.join(doc[i].get_text().split()).split(start)[1].split('Table S')[0].split()
            assert len(values) == n*width
            data = {}
            for j in range(0, len(values), width):
                name, sex, age, *props = values[j:j+width]
                scores = [F(p)*(8 if i == 2 else 4) for p in props]
                assert all(x.denominator == 1 for x in scores)
                if i == 3:
                    assert scores[1]-scores[0] == scores[2] and scores[0] <= 2
                data[name] = (int(age), *map(int, scores))
            assert len(data) == n
            results.append(data)
    return results


def splits(a, b, mode):
    if mode in ('blocks', 'stable', 'naive'):
        yield a, b, F(1,2)
        yield b, a, F(1,2)
    elif mode == 'trials':
        # Condition on how many of the eight choices went to actor A.
        m = a+b
        for x in range(max(0,m-4),min(m,4)+1):
            yield x, m-x, F(comb(4,x)*comb(4,m-x),comb(8,m))
    else:
        raise ValueError(mode)


def shifts(a, b, mode, tie):
    out = Counter()
    for x, y, weight in splits(a, b, mode):
        if mode == 'naive' or (mode == 'stable' and a == x == 2):
            out[y-x] += weight
        elif x == 2:
            for d, p in ((abs(y-x), tie), (-abs(y-x), 1-tie)):
                out[d] += weight*p
        else:
            out[y-x if x < 2 else x-y] += weight
    return out


def ranks(rows):
    sizes = Counter(abs(a-b) for a,b in rows if a != b)
    start, weights = 1, {0:0}
    for size, n in sorted(sizes.items()):
        weights[size] = 2*start+n-1  # twice the midrank
        weights[-size] = -weights[size]
        start += n
    return weights


def distribution(rows, mode, tie=F(1,2), ranked=False):
    if ranked:
        assert mode != 'trials'
        weights = ranks(rows)
    totals = Counter({0:F(1)})
    for a,b in rows:
        nxt = Counter()
        for d,p in shifts(a,b,mode,tie).items():
            for n,q in totals.items():
                nxt[n+(weights[d] if ranked else d)] += p*q
        totals = nxt
    return totals


def infants(path):
    if sha256(Path(path).read_bytes()).hexdigest() != 'f29364655459e043fb996665695a38e2232c9c46c49b0e920fbdb8208e98cbb9':
        raise ValueError('Replication changed')
    with pymupdf.open(path) as doc:
        sizes = ' '.join(doc[6].get_text().split())
        summary = ' '.join(doc[12].get_text().split())
    assert 'social condition (N = 302)' in sizes and 'control condition (N = 265' in sizes
    result = []
    for n, bp in [(302,4934),(265,5585)]:
        assert f'{bp/100:.2f}% of infants chose the Helper' in summary
        k, = [j for j in range(n+1) if abs(j*20000-2*bp*n) < n]
        result.append(F(n-k,n))
    return result


def report(path):
    s1,s2,s3,s4 = read(path)
    social, control = infants(Path(path).with_name("mb"))
    print("infant downward",social,control,float(social-control))
    for label,group in [('all',list(s1.values())),('under nine',[v for v in s1.values() if v[0]<9])]:
        print('hill',label,len(group),list(map(sum,zip(*group)))[1:])
    rows = [(a,b) for age,a,b,d in s3.values()]
    print('S3 baseline, test counts and number of animals', sorted(Counter(rows).items()))
    for k in (0,1,2,'all'):
        vals = [b-a for a,b in rows if k == 'all' or a == k]
        print('baseline',k,'n',len(vals),'up flat down',sum(d>0 for d in vals),
              vals.count(0),sum(d<0 for d in vals),'net',sum(vals))
    obs = sum(b-a for a,b in rows)
    print('total before after',sum(a for a,b in rows),sum(b for a,b in rows))
    weights = ranks(rows)
    score = sum(weights[b-a] for a,b in rows)
    print('twice signed rank sum',score,'weights',weights)
    for mode in ('naive','blocks','stable','trials'):
        for tie in ([0,F(1,2),1] if mode == "stable" else [F(1,2)]):
            dist = distribution(rows,mode,tie)
            mean = sum(n*p for n,p in dist.items())
            tail = sum(p for n,p in dist.items() if n >= obs)
            print(mode,'tie',tie,'mean',mean,'tail',tail, f'{float(tail):.5f}')
            if mode != 'trials':
                rdist = distribution(rows,mode,tie,ranked=True)
                rt = sum(p for n,p in rdist.items() if n >= score)
                print('  rank tail',rt,f'{float(rt):.5f}')
    for i, study in enumerate((s1,s2,s3,s4),1):
        adults = [v for v in study.values() if v[0]>=9]
        if i in (1,4):
            print('adult test minus control', i, sorted(Counter(v[1]-v[2] for v in adults).items()))
        print('adult totals',i,len(adults),list(map(sum,zip(*adults)))[1:])
    for i, study in enumerate((s1,s2,s3),1):
        pairs = []
        for name in sorted(study.keys() & s4.keys()):
            age, *v = study[name]
            age4, dominant, control = s4[name]
            if min(age,age4) >= 9:
                score = [v[0]-v[-1], v[0]-4, v[-1]][i-1]
                pairs.append((score, dominant-control))
        print('both positive, first only, fourth only, neither',
              [sum((a>0,b>0)==pair for a,b in pairs)
               for pair in [(True,True),(True,False),(False,True),(False,False)]])
        print('adult overlap',i,'vs 4',len(pairs),sorted(Counter(pairs).items()))


if __name__ == '__main__':
    report(sys.argv[1])

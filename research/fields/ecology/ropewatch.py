"""Access prediction from a coarse cue in initially mutual trials."""
from fractions import Fraction as Q
from hashlib import sha256
from pathlib import Path
import re
import sys

from foodroute import counts


def plot(path):
    assert sha256(path.read_bytes()).hexdigest() == '15d9b4e355ddda4f1dde550e085ed71063a7db5660656e1fadcbde800bb47fc3'
    values = re.findall(r'"(mutual|solo) side", "(low|high)", ([.0-9]+)', path.read_text())
    assert len(values) == 4
    return {(r,s):Q(v) for r,s,v in values}


def fits(value):
    # At most one unit in the fifth decimal, allowing truncation or rounding.
    return [(k,Q(n,2)) for n in (238,239,240) for k in range(121)
            if abs(Q(2*k,n)-value) <= Q(1,100000)]


def overlaps(n, d, ineffective):
    return range(max(0,d+ineffective-n), min(d,ineffective)+1)


def worlds(near, far):
    # Paper reports 32 initially mutual ineffective contacts, 36 solo.
    # Of all 68 such trials only one was near. Its initial route is unknown.
    for i in [0,1]:
        j = 32-i
        assert (1-i)+(67-j) == 36
        for a in overlaps(120,near,i):
            for b in overlaps(119,far,j):
                yield (i-a,j-b)  # cue without a final change


def gain(n,d,false,ratio,missed=0):
    """Fixed rule relative to best constant action, in missed-opportunity units.

    Contest unless cued. Missed counts undetected true cues. Keep false cues.
    """
    base = min(d*ratio,n-d)
    return base - (missed*ratio+false)


def bounds(values):
    seq = list(values)
    return min(seq),max(seq)


def report(folder):
    near, far, solo, zero = map(sum,zip(*counts(folder/'seesaw.docx')))
    assert (near,far,solo,zero)==(45,16,23,0)
    v = plot(folder/'code')
    for cell,val in v.items():
        print(*cell,'matches',[(k,str(n)) for k,n in fits(val)] if val else 'zero')
    for axis in (0,1):
        for label in sorted({k[axis] for k in v}):
            avg = sum(t for k,t in v.items() if k[axis]==label)/2
            print(label,'mean percent %.4f' % (100*avg))
    for f in (far,far+1):
        joint = list(worlds(near,f))
        print('far changes',f,'joint allocations',len(joint))
        for idx,(n,d) in enumerate([(120,near),(119,f)]):
            false = [pair[idx] for pair in joint]
            print('n',n,'false',bounds(false),'change given cue %.4f to %.4f' %
                  bounds(d/(d+x) for x in false))
            for ratio in [Q(1,4),Q(1,2),1,2,4]:
                g = [gain(n,d,x,ratio) for x in false]
                print('cost',ratio,'fixed gain %.2f to %.2f' % bounds(g),
                      'optimal %.2f to %.2f' % bounds(max(0,y) for y in g))
        print('pooled equal-cost fixed gain',bounds(near+f-x-y for x,y in joint))
    print('near equal-cost worst gain with missed true cues')
    for k in [0,10,20,30,40,43,44,45]:
        print(k,gain(120,near,1,1,k))


if __name__ == '__main__':
    report(Path(sys.argv[1]))

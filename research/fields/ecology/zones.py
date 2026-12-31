"""Read S7 bars from the embedded raster. All inferred counts are hypothetical."""
from statistics import median
import sys
import numpy as np
import pymupdf as pdf

LAYERS = "IV-1A IV-1B IV-2 IV-2B V-1A V-1B V-2 4 5A 5B 5C 5D 6A 6B 6C 7".split()
NISP = (399,781,1492,29,440,558,890,1188,393,301,901,20,65,26,145,29)
CAPTION = 6603
FRONT, REAR, CENTRE = (2,3), (4,5,6), (7,)
WIDTH = 642


def bars(path):
    with pdf.open(path) as doc:
        m = pdf.Pixmap(doc, doc[11].get_images()[0][0])
        assert (m.width,m.height) == (1185,981)
        def edge(y, channel):
            def hit(x):
                rgb = m.pixel(x,y)
                return rgb[channel] - max(rgb[1],rgb[2-channel]) > 65
            return max((x-396 for x in range(397,750) if hit(x)),default=0)
        def length(y, channel):
            return median(edge(j, channel) for j in range(y-1,y+2))
        return [(length(y,0),length(y+5,0),length(y+15,2))
                for y in (round(56.5+i*53.63) for i in range(16))]


def candidates(row, nmax, slack):
    for n in range(1,nmax+1):
        intervals = [(max(0, -(-(x-slack)*n//WIDTH)), min(n,(x+slack)*n//WIDTH))
                     for x in row]
        if all(lo<=hi for lo,hi in intervals):
            yield n,intervals


def possible(options):
    """Bit i indicates a feasible total of i specimens."""
    bits = 1
    for choices in options:
        nxt = 0
        for n in choices:
            nxt |= bits << n
        bits = nxt
    return bits


def states(opts, group):
    """Exact marginal extrema, separately for cuts, percussion and teeth."""

    # Maximize both the negative lower bound and the upper bound.
    state = np.zeros((1,6),dtype=int)
    for i in group:
        new = np.full((len(state)+max(opts[i]),6),-10**8,dtype=int)
        for n,r in opts[i].items():
            inc = [v for a,b in r for v in (-a,b)]
            part = new[n:n+len(state)]
            np.maximum(part,state+inc,out=part)
        state = new
    return state


def ranges(opts, group, total):
    state = states(opts, group)
    other = possible([o for i,o in enumerate(opts) if i not in group])
    valid = [n for n in range(1,min(total+1,len(state)))
             if state[n,0]>-10**7 and (other >> (total-n)) & 1]
    if not valid:
        raise ValueError("no compatible allocation")
    maxima = (state[valid]/np.array(valid)[:,None]).max(axis=0)
    return [(float(-a),float(b)) for a,b in zip(maxima[::2],maxima[1::2])]


def reversal(opts, front, rear):
    """Largest total permitting rear tooth fraction <= front tooth fraction."""
    a,b = states(opts,front), states(opts,rear)
    outside = sum(max(o) for i,o in enumerate(opts) if i not in front+rear)
    best = None
    for i in range(1,len(a)):
        if a[i,5]<0:
            continue
        js = (b[:,4]*i + a[i,5]*np.arange(len(b)) >= 0).nonzero()[0]
        if len(js):
            j = int(js[-1])
            row = (outside+i+j,i,int(a[i,5]),j,int(-b[j,4]))
            if best is None or row>best:
                best = row
    return best


def report(data):
    print("listed",sum(NISP),"caption",CAPTION,"difference",sum(NISP)-CAPTION)
    print("layer listed | pixels | cut percussion tooth (%) | feasible n at 3px (number min max)")
    for name,row,n in zip(LAYERS,data,NISP,strict=True):
        opts = dict(candidates(row,n,3))
        print(name,n,row,*(f"{x*100/WIDTH:.2f}" for x in row),len(opts),min(opts),max(opts))
    for slack in (2,3,5):
        opts = [dict(candidates(r,n,slack)) for r,n in zip(data,NISP)]
        print("pixels",slack,"empty layers",[l for l,o in zip(LAYERS,opts) if not o])
        if not (possible(opts)>>CAPTION)&1:
            print("no solution")
            continue
        print("largest total with tooth reversal (total,front n,front marked,rear n,rear marked)",
              reversal(opts,FRONT,REAR))
        for label,group in [("front",FRONT),("centre",CENTRE),("rear",REAR)]:
            print(label,*(f"{a*100:.3f}..{b*100:.3f}" for a,b in ranges(opts,group,CAPTION)))


if __name__ == "__main__":
    report(bars(sys.argv[1]))

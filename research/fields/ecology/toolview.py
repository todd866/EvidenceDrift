"""Enumerate tables compatible with rounded summaries in Yamamoto et al. (2012)."""
from itertools import product
from math import comb
from fractions import Fraction
from functools import lru_cache

# Total offer percentage and individual tool percentages in tenths of a percent.
# Fifth animal's percentage is for brush offers. Only the denominator is used.
RATES = [(908,(875,974,935,780,795)),(958,(894,889,1000,930,553)),(979,(813,957,1000))]


def rounded(n,d,x):
    return (2*x-1)*d <= 2000*n < (2*x+1)*d


def denominators(stage):
    overall,rates = RATES[stage]
    options = [[(n,d) for d in range(1,49) for n in range(d+1) if rounded(n,d,x)]
               for x in rates]
    for v in product(*options):
        if rounded(sum(d for n,d in v),48*len(v),overall):
            yield v[:3]


@lru_cache(None)
def fisher(a,b,c,d):
    n = a+b+c+d
    def weight(x):
        return comb(a+c,x)*comb(b+d,a+b-x)
    w = weight(a)
    return Fraction(sum(t for i in range(a+b+1) if (t:=weight(i))<=w),comb(n,a+b))


def digitize(path):
    from PIL import Image
    from hashlib import sha256
    from pathlib import Path
    assert sha256(Path(path).read_bytes()).hexdigest()=='0b814750dc7ffbf92acec7b1c3627586192ae823848b22dc173f1937eb730787'
    im = Image.open(path).convert('RGB')
    # Panel top, baseline and bar centres in pixels.
    for top,base,x1,x2 in [(229,387,72,132),(228,389,209,272),(229,388,352,419)]:
        def height(x,sign):
            for y in range(top,base):
                r,g,b = im.getpixel((x,y))
                if sign*(b-r)>80:
                    return round(72*(base-y+.5)/(base-top))
            raise ValueError('missing colour')
        yield tuple(height(x,s) for x in (x1,x2) for s in (1,-1))


def outcomes(bars,tools,width):
    # Cumulative bar boundaries in units of one trial per task.
    for a,r,c,s in product(*(range(v-width,v+width+1) for v in bars)):
        if r+s==tools and 0<=a<=r<=72 and 0<=c<=s<=72:
            yield a+s-c


def report(path):
    for stage,bars in enumerate(digitize(path)):
        counts = list(denominators(stage))
        (tools,offers), = set((sum(n for n,d in v),sum(d for n,d in v)) for v in counts)
        (correct,) = outcomes(bars,tools,0)
        print(stage+1,'compatible counts',counts)
        print('bars',bars,'offers',offers,'tools',tools,'right',correct,'wrong',tools-correct,
              'above half of tools',correct-tools/2)
        for width in (1,2):
            v = list(outcomes(bars,tools,width))
            print('width',width,'correct',min(v),max(v))
    # Pal offered tools on every reconstructed opaque trial.
    p = {fisher(x,24-x,y,24-y) for x,y in product(range(25),repeat=2)}
    print('nearest two-sided p to .084',round(float(min(p,key=lambda q:abs(q-Fraction(84,1000)))),8))
    print('matches at three decimals',sum(Fraction(167,2000)<=q<Fraction(169,2000) for q in p))


if __name__=='__main__':
    import sys
    report(sys.argv[1])

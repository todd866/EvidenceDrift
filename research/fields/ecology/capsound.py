"""Playback sensitivity from Wheeler & Hammerschmidt, Fig. 2 and Methods."""
from fractions import Fraction as F
from functools import lru_cache
from math import comb

# escape, vigilance alone, no response
FALSE = (7,4,1)
PREDATOR = (2,8,2)


def fisher(x,y):
    # Both samples have 12 trials. Order tables by conditional probability.
    weights = {i:comb(12,i)*comb(12,x+y-i)
               for i in range(max(0,x+y-12), min(12,x+y)+1)}
    return F(sum(w for w in weights.values() if w<=weights[x]),sum(weights.values()))


@lru_cache(None)
def profiles(hit,miss,k,minimum=(0,0)):
    """Unordered stimulus profiles, with a pair of hit/miss counts per sound."""
    if k==0:
        return ((),) if hit+miss==0 else ()
    out = []
    for a in range(hit+1):
        for b in range(miss+1):
            if (a,b)<minimum or not 1<=a+b<=hit+miss-k+1:
                continue
            for tail in profiles(hit-a,miss-b,k-1,(a,b)):
                out.append(((a,b),)+tail)
    return tuple(out)


def means(hit,k,drop=0):
    for p in profiles(hit,12-hit,k):
        rates = sorted(F(a,a+b) for a,b in p)
        yield sum(rates[:k-drop])/(k-drop)
        yield sum(rates[drop:])/(k-drop)


def bounds(x,y,drop):
    a,b = list(means(x,11,drop)),list(means(y,8))
    return min(a),max(a),min(b),max(b),min(a)-max(b),max(a)-min(b)


def main():
    for label,i in (('escape',1),('any',2)):
        x,y = sum(FALSE[:i]),sum(PREDATOR[:i])
        print(label,x,y,'of 12 each, Fisher',f'{float(fisher(x,y)):.6f}')
        print('drop false stimuli | false min max | predator min max | gap min max')
        for d in (0,1,2):
            print(d,*bounds(x,y,d))
    print('ignore difference, feeding minus playback (points)',
          *(round(100*float(F(74,105)-F(x,12)),3) for x in (1,2)))


if __name__ == '__main__':
    main()

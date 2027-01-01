"""Reconstruct Lamalera allocation by basis of claim, Alvard & Nolin pp. 542–543."""
from fractions import Fraction as F
from itertools import product

TOTAL, CREW, CORPORATE, CRAFT, LAND = 40103,22531,10887,4031,2652
WHALE, WCREW, COUNT = 20514,8345,3
DUE, EXTRA, ROTATING, HOURS = 25104,2573,1304,57722
SIZES = (7798,6178,6536)
OTHER, OCREW = TOTAL-WHALE, CREW-WCREW


def season(n, change=F(0)):
    # Fixed non-sperm-whale catch. Alter the fraction owed as whale crew shares.
    return OTHER+n*F(WHALE,COUNT), OCREW+n*(F(WCREW,COUNT)+change*F(WHALE,COUNT))


def crossing(change=F(0)):
    # The first average-sized whale count for which crew claims are below half.
    decrement = WHALE-2*(WCREW+change*WHALE)
    if decrement<=0:
        return None
    return (2*OCREW-OTHER)*COUNT//decrement+1


def extra(sizes, change=F(0)):
    # Keep the actual season intact, altering only the added catches.
    added = sum(sizes)
    return TOTAL+added, CREW+added*(F(WCREW,WHALE)+change)


def main():
    print('category kg crew residual crew%')
    for label,q,c in [('sperm',WHALE,WCREW),('rest',OTHER,OCREW),('all',TOTAL,CREW)]:
        print(label,q,c,q-c,f'{100*c/q:.3f}')
    print('corporate and craft',CORPORATE+CRAFT,'percent',round(100*(CORPORATE+CRAFT)/TOTAL,3))
    print('component shortfall',TOTAL-CREW-CORPORATE-CRAFT-LAND)
    print('kg per hunter-hour, crew, all due, all minus rotating',
          *(round(x/HOURS,5) for x in (CREW,DUE,DUE-ROTATING)))
    print('whale count, kg, crew kg, crew%, crew kg/h at fixed effort')
    for n in (0,3,6,7,8,F(123,10)):
        q,c = season(n)
        print(float(n),round(float(q),2),round(float(c),2),round(float(100*c/q),3),round(float(c/HOURS),4))
    print('added kg at break-even',float(F((2*CREW-TOTAL)*WHALE,WHALE-2*WCREW)))
    for k in (3,4,5):
        cases = [extra(sizes) for sizes in product(SIZES,repeat=k)]
        ratios = [float(100*c/q) for q,c in cases]
        print('added',k,'crew% range',round(min(ratios),3),round(max(ratios),3),
              'sequences below half',sum(2*c<q for q,c in cases),'of',len(cases))
    print('whale crew percentage point shift and first count below half')
    for d in (-5,-2,0,2,5,10):
        print(d,crossing(F(d,100)))


if __name__ == '__main__':
    main()

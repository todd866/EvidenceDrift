"""Public contest, alternatives, and the value of protection. Synthetic units."""
from fractions import Fraction as Q


def entry(x):
    return min(Q(1),max(Q(0),x))


def surplus(x):
    p = entry(x)
    return x*p-p*p/2


def choice(outside, linked, benefit=Q(3,5), relief=Q(1,10), cost=Q(1,25)):
    # Compared with the same outside option, entering adds x minus a
    # heterogeneous private cost uniform on [0,1]. Protection changes x.
    x = benefit+(linked-1)*outside
    return (entry(x),entry(x+relief),surplus(x+relief)-surplus(x)-cost)


def run():
    print("outside link entry protected_entry mean_advantage")
    for h in (Q(0),Q(1,4),Q(1,2),Q(3,4)):
        for q in (Q(0),Q(1,2),Q(1),Q(3,2)):
            print(*(f"{float(z):.4f}" for z in (h,q,*choice(h,q))))
    print("extra pressures at outside=0.5 link=0")
    for hazard in [Q(0),Q(1,40),Q(1,20)]:
        print(float(hazard),float(hazard+choice(Q(1,2),Q(0))[2]))


if __name__=="__main__":
    run()

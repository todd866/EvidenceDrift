"""PMHC, doi:10.1016/j.jval.2026.10.007. Aggregate arithmetic only."""
from fractions import Fraction as F

# Healthcare perspective, table 3 and planned missingness scenario.
value = 30000
for h, cost, net, icer, printed in [
    (1,1710,445,23809,"0.07"),
    (2,1610,3142,10161,"0.16"),
    (3,1551,5746,6376,"0.24"),
    ("catch-up",1551,1712,14260,"0.109")
]:
    q = F(cost+net,value)
    # Allow euro rounding of the inputs to each point summary.
    assert abs(q-F(printed)) <= F(1,2*10**len(printed.split('.')[1]))
    assert F(2*cost-1,2*icer+1) <= q+F(1,value)
    assert F(2*cost+1,2*icer-1) >= q-F(1,value)
    print(h, "implied QALYs", float(q))
print("fraction removed from modeled health gain",float(F(5746-1712,5746+1551)))
print("fraction removed from modeled net benefit",float(F(5746-1712,5746)))
for a,b in [(1,0),(0,1),(1,1)]:
    print("usual care advantage at 24,36 months in ratio",a,b,
          "scale at break-even",float(F(1712,15000*(2*a+b))))
# Alternate path starts from year-one gain and keeps all three years of cost.
early = 1710+445-1551
print("immediate equality net",early,"break-even mean advantage years 2-3",
      float(F(early,2*value)))

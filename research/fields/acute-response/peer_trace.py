"""PMC7518881 Table 2, PMC7012386 Table 2. Printed rows, not patient data."""
from scipy.stats import f
outcomes=[('empowerment',3.99,.008),('integration',12.13,.024),
          ('efficacy',11.20,.022),('symptoms',4.49,.009),('hopelessness',4.36,.009)]
def eta(x,k,d):
    return x*k/(x*k+d)
for label,x,e in outcomes:
    # Include both rounding endpoints, conservative for a non-overlap test.
    assert eta(x-.005,3,491)>e+.0005
    assert round(eta(x,1,493),3)==e
    print(label,e,round(eta(x,3,491),5),round(eta(x,1,493),5),
          'p at printed df', [float(f.sf(x,k,494-k)) for k in (3,2,1)])
# Absolute t, thousandths of partial eta squared, all rows in Table 2.
rows=[
 [(4.12,121),(2.82,61),(3.49,90)],
 [(7.45,311),(.65,3),(1.49,18)],
 [(3.75,103),(.41,1),(7.75,328)],
 [(3.04,70),(11.02,497),(2.61,52)],
 [(5.37,190),(1.61,21),(.35,1)],
 [(2.05,33),(3.18,76),(5.55,200)],
 [(1.58,20),(1.45,17),(.82,5)],
 [(1.56,19),(1.48,18),(3.15,75)],
 [(.58,3),(.40,1),(5.06,172)],
 [(.81,5),(4.38,135),(.73,4)]]
def compatible(t,e,d):
    return (eta((t-.005)**2,1,d)<=(e+.5)/1000 and
            eta((t+.005)**2,1,d)>=(e-.5)/1000)
def misses(d):
    return [(i,j) for i,row in enumerate(rows) for j,(t,e) in enumerate(row)
            if not compatible(t,e,d)]
print('df 124 misses',misses(124),'compatible df',
      [d for d in range(1,163) if not misses(d)])

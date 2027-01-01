import Std
namespace Households

/-- Two full sibship schedules with at most five children per family.
The signed changes in numbers of families of sizes 1 through 5 are a..e.
Inclusion-exclusion gives the missing family-count contrast. -/
theorem unseen (a b c d e : Int)
    (children : a+2*b+3*c+4*d+5*e=0)
    (pairs : b+3*c+6*d+10*e=0)
    (triples : c+4*d+10*e=0) :
    a+b+c+d+e = -(d+5*e)+e := by omega

/-- A sharp upper bound at 24 children, without enumerating partitions.
Positive and negative changes each cost children in their own schedule. -/
theorem ceiling24 (a b c d e : Int)
    (children : a+2*b+3*c+4*d+5*e=0)
    (pairs : b+3*c+6*d+10*e=0)
    (triples : c+4*d+10*e=0)
    (ac : a+3*c ≤ 24) (ad : a+4*d ≤ 24)
    (nd : -2*b-4*d ≤ 24) :
    a+b+c+d+e ≤ 2 := by omega
end Households

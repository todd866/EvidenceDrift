import Std
namespace Linked

-- For groups of three and four, delete one from each.
-- Strictly positive gap remains if the worst deletions leave it positive.
theorem dropPair (early late largestEarly smallestLate e l : Int)
    (bound : 3 * (early - largestEarly) > 2 * (late - smallestLate))
    (he : e ≤ largestEarly) (hl : smallestLate ≤ l) :
    3 * (early - e) > 2 * (late - l) := by omega

-- At a given breadth a sum can hide an exchange of millimetres.
theorem sameSum (arch midline delta : Nat) (ok : delta ≤ midline) :
    arch + delta + (midline - delta) = arch + midline := by omega

-- At least two of the 35 assignments tie or exceed the observed
-- absolute gap if exchanging a tied pair produces another assignment.
theorem tieSwap (early late a b : Int) (same : a = b) :
    4 * (early - a + b) - 3 * (late - b + a) = 4 * early - 3 * late := by omega
end Linked

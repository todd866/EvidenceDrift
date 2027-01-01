import Std

namespace BoulderFollow

-- 18 of 36 versus 4 of 23, with 3 and 5 unobserved outcomes.
-- Clearing denominators, the minimal difference is 5/46.
theorem halfBound (x y : Nat) (hy : y ≤ 5) :
    46 * 36 * (4 + y) + 5 * 36 * 23 ≤ 46 * 23 * (18 + x) := by omega

-- 3 of 12 versus 4 of 14. The two unknown outcomes can reverse the order.
theorem threeQuarterOrder (z : Nat) :
    14 * (3 + z) > 12 * 4 ↔ 1 ≤ z := by omega

#print axioms halfBound
#print axioms threeQuarterOrder
end BoulderFollow

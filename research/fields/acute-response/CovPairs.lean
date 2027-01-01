import Std

namespace CovPairs

-- Missing binary outcomes can add up to three and two events.
theorem direction (a b : Nat) (ha : a ≤ 3) (hb : b ≤ 2) :
    (15 + a) * 20 > (10 + b) * 19 ∧ (7 + a) * 20 > (5 + b) * 19 := by
  omega

-- Apply direction separately to each outcome, allowing different completions.
-- Among responders x and y are the intersections of use and positive screen.
theorem overlap (x y : Nat) (unionA : 15 + 7 ≤ 16 + x) (subsetB : y ≤ 5) :
    6 ≤ x ∧ x * 18 > y * 16 := by omega

-- The intersection contrast can reverse under missingness.
example : 6 * 20 < (5 + 2) * 19 := by decide

end CovPairs

import Std

namespace RiskNorth

-- The two prior-use subsets have sizes 22 and 46. Their union is
-- disjoint from the earlier cohort under a common prior-use definition.
theorem turnover (common sharedPrior : Nat)
    (capacity : common + 22 + 46 ≤ 801 + sharedPrior) :
    21 ≤ (754 - common) + sharedPrior := by omega

theorem nested (sharedPrior : Nat)
    (capacity : 754 + 22 + 46 ≤ 801 + sharedPrior) :
    21 ≤ sharedPrior := by omega

-- Equality is feasible for the count constraints alone.
example : 733 + 22 + 46 = 801 ∧ 754 - 733 = 21 := by decide
example : 754 + 22 + 46 = 801 + 21 := by decide

end RiskNorth

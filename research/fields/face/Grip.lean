import Std

namespace TwinGrowth

-- Correlations in ten-thousandths. If cross zero, the covariance
-- bound on pair differences puts a ceiling on rating resemblance t.
theorem ceiling (t : Int)
    (h : 2800^2 ≤ (10000-t)*(10000-8000)) : t ≤ 6080 := by
  omega

-- Both covariance allocations fit the common and individual budgets.
theorem allocations :
    ∀ c ∈ ([0,14,28] : List Nat), c^2 ≤ 50*80 ∧ (28-c)^2 ≤ 50*20 := by
  decide

end TwinGrowth

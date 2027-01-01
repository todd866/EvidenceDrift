import Std

namespace ScreenBridge

-- Each selected trial occupies one slot in its population stratum.
-- r and c count randomised and other controlled trials respectively.
theorem required_other (r c total cap : Nat)
    (split : r + c = total) (available : r ≤ cap) : total - cap ≤ c := by
  omega

-- AHRQ Tables 8 and 9. Other strata can only increase the bound.
theorem prevalence (rp cp rg cg : Nat)
    (postpartum : rp + cp = 5) (pregnant : rg + cg = 1)
    (postCap : rp ≤ 4) (pregCap : rg = 0) : 2 ≤ cp + cg := by
  omega

theorem remission (rg cg : Nat)
    (pregnant : rg + cg = 1) (pregCap : rg = 0) : cg = 1 := by
  omega

-- Both analyses can include the same antenatal study.
example : (4 + 1 = 5) ∧ (0 + 1 = 1) ∧ (1 + 1 = 2) := by decide

end ScreenBridge

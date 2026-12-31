import Std
namespace Springs

-- Years before present in the five printed two-sigma boxes, in
-- sample order 18-17.1 to .3 followed by 18-16.1 and .2.
def fits (a b c d e : Int) : Prop :=
  (99700 ≤ a ∧ a ≤ 106100) ∧ (100000 ≤ b ∧ b ≤ 104200) ∧
  (102230 ≤ c ∧ c ≤ 104390) ∧ (107600 ≤ d ∧ d ≤ 113600) ∧
  (103700 ≤ e ∧ e ≤ 108100)

-- No single event covers all five, but two distinct dates suffice.
theorem distinct {a b c d e : Int} (h : fits a b c d e) : b < d := by
  unfold fits at h
  omega

-- At fixed occupation age 105200, at least one sample (e) must
-- lie within 2900 years, and this bound is sharp.
theorem near {a b c d e : Int} (h : fits a b c d e) :
    105200 - 2900 ≤ e ∧ e ≤ 105200 + 2900 := by
  unfold fits at h
  omega

example : fits 102300 102300 102300 108100 108100 ∧
    105200 - 102300 = (2900 : Int) ∧ 108100 - 105200 = (2900 : Int) := by unfold fits; omega

example : fits 105200 102300 102300 108100 105200 := by unfold fits; omega
end Springs

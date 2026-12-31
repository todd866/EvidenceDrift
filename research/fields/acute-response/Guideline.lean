import Std
namespace Guideline

-- Positive work ability is favourable. Positive loss is unfavourable.
-- Express both as intervention minus comparator on a lower-is-better scale.
inductive Measure where
  | ability
  | loss

def contrast (m : Measure) (a b : Int) : Int :=
  match m with
  | .ability => b - a
  | .loss => a - b

theorem opposite (a b : Int) (h : b < a) :
    contrast .ability a b < 0 ∧ 0 < contrast .loss a b := by
  simp only [contrast]
  omega

-- A symmetric interval centred on a value printed as -0.19 and
-- starting at -0.43 must reach above zero even with rounding.
-- Units are thousandths of one standard deviation.
theorem upper (mid lo hi : Int)
    (hm : -195 ≤ mid ∧ mid ≤ -185)
    (hl : -435 ≤ lo ∧ lo ≤ -425)
    (sym : lo + hi = 2*mid) : 35 ≤ hi ∧ hi ≤ 65 := by omega

end Guideline

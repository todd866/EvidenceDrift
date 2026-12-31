import Std

namespace HkPost

-- Any completion of the 16 unknown six-month results per arm.
theorem six (i c : Nat) (hi : i ≤ 16) (hc : c ≤ 16) :
    30 + i + 5 ≤ 51 + c ∧ 51 + c ≤ 30 + i + 37 := by omega

-- Expected interview cases per 100 replications of the observed sample.
-- r denotes the percentage of screen negatives meeting interview criteria.
def control (r : Nat) := 51 * 44 + 164 * r
def intervention (r : Nat) := 30 * 44 + 185 * r

theorem sameRate (r : Nat) :
    control r + 21*r = intervention r + 924 := by
  unfold control intervention
  omega

theorem flip : intervention 3 < control 3 ∧ control 3 < intervention 8 := by
  unfold control intervention
  omega

-- A common sensitivity and specificity instead give observed gap = J * true gap.
-- For J in (0,1], the true gap cannot be smaller (integer-scaled rates).
theorem commonTest (num den gap obs : Nat)
    (valid : num ≤ den) (d : 0 < den) (h : num * gap = den * obs) :
    obs ≤ gap := by
  have e : den * obs ≤ den * gap := h ▸ Nat.mul_le_mul_right gap valid
  exact Nat.le_of_mul_le_mul_left e d
end HkPost

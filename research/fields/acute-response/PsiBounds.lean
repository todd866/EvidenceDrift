import Std

namespace PsiBounds

-- Extra successes among the three and nine excluded observations.
theorem response_margin (x y : Nat) (hy : y ≤ 9) :
    51 * (5 + y) + 346 ≤ 53 * (20 + x) := by omega

theorem remission_tipping (x y : Nat) (hy : y ≤ 9) :
    53 * (12 + x) ≤ 51 * (4 + y) ↔ x = 0 ∧ y = 9 := by omega

end PsiBounds

import Std

namespace SurvivalAudit

-- Information contributions use a common positive scale. Each event
-- contributes at most a quarter unit. No statistical model is fitted here.
theorem capacity (scale : Nat) (xs : List Nat)
    (h : ∀ x ∈ xs, 4*x ≤ scale) : 4*xs.sum ≤ xs.length*scale := by
  induction xs with
  | nil => simp
  | cons x xs ih =>
    have a := h x (by simp)
    have b := ih (fun y hy => h y (by simp [hy]))
    simp only [List.sum_cons, List.length_cons, Nat.succ_mul]
    omega

-- u/d bounds SE from above. Inverse-information variance requires
-- d² * scale ≤ u² * total information.
theorem necessary (scale u d n : Nat) (xs : List Nat) (hs : 0 < scale)
    (events : xs.length ≤ n) (h : ∀ x ∈ xs, 4*x ≤ scale)
    (precision : d*d*scale ≤ u*u*xs.sum) : 4*(d*d) ≤ n*(u*u) := by
  apply Nat.le_of_mul_le_mul_right _ hs
  calc
    _ = 4*(d*d*scale) := by ac_rfl
    _ ≤ 4*(u*u*xs.sum) := Nat.mul_le_mul_left _ precision
    _ = (4*xs.sum)*(u*u) := by ac_rfl
    _ ≤ (n*scale)*(u*u) := Nat.mul_le_mul_right _
      (Nat.le_trans (capacity scale xs h) (Nat.mul_le_mul_right scale events))
    _ = _ := by ac_rfl

end SurvivalAudit

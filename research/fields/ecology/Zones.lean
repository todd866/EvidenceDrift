import Std
namespace Zones

-- Compare any nonempty weighted pools when all front rates are
-- bounded by 134/642 and all rear rates are at least 139/642.
theorem cutOrder (f r nf nr : Nat) (hf : 642*f ≤ 134*nf)
    (hr : 139*nr ≤ 642*r) (pf : 0 < nf) (pr : 0 < nr) :
    f*nr < r*nf := by
  have h₁ := Nat.mul_le_mul_right nr hf
  have h₂ := Nat.mul_le_mul_right nf hr
  have h₃ := Nat.mul_pos pf pr
  rw [Nat.mul_assoc, Nat.mul_assoc] at h₁ h₂
  rw [Nat.mul_comm nr nf] at h₂
  omega

theorem exampleReversal : (29 : Nat)*1517 < 67*662 ∧ 6421 < (6603 : Nat) := by decide
end Zones
